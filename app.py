
from pathlib import Path
import uuid

from flask import (
    Flask,
    jsonify,
    render_template,
    request,
    send_from_directory,
    url_for
)
from werkzeug.utils import secure_filename

from config import Config
from backend.database import get_connection, initialize_database
from ai_engine.detector import analyze_image


app = Flask(
    __name__,
    template_folder="frontend",
    static_folder="frontend",
    static_url_path="/static"
)

app.config.from_object(Config)

Path(Config.UPLOAD_FOLDER).mkdir(parents=True, exist_ok=True)
Path(Config.OUTPUT_FOLDER).mkdir(parents=True, exist_ok=True)

initialize_database()


def allowed_image(filename):
    return (
        "." in filename
        and filename.rsplit(".", 1)[1].lower()
        in Config.ALLOWED_IMAGE_EXTENSIONS
    )


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/api/health", methods=["GET"])
def health():
    return jsonify({
        "status": "online",
        "application": "PATHGUARD AI"
    })


@app.route("/api/dashboard", methods=["GET"])
def dashboard():
    with get_connection() as connection:
        verified_hazards = connection.execute(
            "SELECT COUNT(*) FROM hazards WHERE verification_status = 'verified'"
        ).fetchone()[0]

        reports = connection.execute(
            "SELECT COUNT(*) FROM reports"
        ).fetchone()[0]

        alerts = connection.execute(
            "SELECT COUNT(*) FROM alerts"
        ).fetchone()[0]

        pending_reports = connection.execute(
            "SELECT COUNT(*) FROM reports WHERE status = 'pending'"
        ).fetchone()[0]

    return jsonify({
        "verified_hazards": verified_hazards,
        "reports": reports,
        "alerts": alerts,
        "pending_reports": pending_reports
    })


@app.route("/api/analyze", methods=["POST"])
def analyze():
    if "media" not in request.files:
        return jsonify({"error": "No image was provided."}), 400

    file = request.files["media"]

    if not file or file.filename == "":
        return jsonify({"error": "Please select an image."}), 400

    if not allowed_image(file.filename):
        return jsonify({
            "error": "Only JPG, JPEG and PNG images are supported."
        }), 400

    original_name = secure_filename(file.filename)
    extension = original_name.rsplit(".", 1)[1].lower()
    filename = f"{uuid.uuid4().hex}.{extension}"
    upload_path = Path(Config.UPLOAD_FOLDER) / filename

    file.save(upload_path)

    try:
        result = analyze_image(upload_path)

        output_filename = Path(result["output_path"]).name

        return jsonify({
            "success": True,
            "filename": filename,
            "width": result["width"],
            "height": result["height"],
            "detections": result["detections"],
            "output_url": url_for(
                "serve_output",
                filename=output_filename
            )
        })

    except (ValueError, FileNotFoundError) as error:
        upload_path.unlink(missing_ok=True)
        return jsonify({"error": str(error)}), 400

    except Exception:
        upload_path.unlink(missing_ok=True)
        app.logger.exception("Image analysis failed.")
        return jsonify({
            "error": "Image analysis failed. Please try another image."
        }), 500


@app.route("/outputs/<path:filename>", methods=["GET"])
def serve_output(filename):
    return send_from_directory(Config.OUTPUT_FOLDER, filename)


@app.route("/api/hazards", methods=["GET"])
def get_hazards():
    with get_connection() as connection:
        rows = connection.execute(
            "SELECT * FROM hazards ORDER BY created_at DESC"
        ).fetchall()

    return jsonify({
        "hazards": [dict(row) for row in rows]
    })


@app.route("/api/hazards", methods=["POST"])
def create_hazard():
    data = request.get_json(silent=True) or {}

    required = [
        "title",
        "hazard_type",
        "latitude",
        "longitude",
        "severity"
    ]

    if any(data.get(field) in (None, "") for field in required):
        return jsonify({
            "error": "Please provide all required hazard details."
        }), 400

    try:
        latitude = float(data["latitude"])
        longitude = float(data["longitude"])
    except (TypeError, ValueError):
        return jsonify({"error": "Invalid coordinates."}), 400

    if not (-90 <= latitude <= 90 and -180 <= longitude <= 180):
        return jsonify({"error": "Coordinates are out of range."}), 400

    with get_connection() as connection:
        cursor = connection.execute(
            """
            INSERT INTO hazards (
                title,
                hazard_type,
                description,
                latitude,
                longitude,
                severity,
                verification_status,
                confidence,
                evidence_path
            )
            VALUES (?, ?, ?, ?, ?, ?, 'pending', ?, ?)
            """,
            (
                str(data["title"]).strip(),
                str(data["hazard_type"]).strip(),
                data.get("description", ""),
                latitude,
                longitude,
                str(data["severity"]).strip(),
                data.get("confidence"),
                data.get("evidence_path")
            )
        )

        hazard_id = cursor.lastrowid

    return jsonify({
        "success": True,
        "hazard_id": hazard_id,
        "verification_status": "pending"
    }), 201


@app.route("/api/hazards/<int:hazard_id>/review", methods=["POST"])
def review_hazard(hazard_id):
    data = request.get_json(silent=True) or {}
    decision = str(data.get("decision", "")).lower().strip()
    notes = data.get("reviewer_notes", "")

    if decision not in ("verified", "rejected"):
        return jsonify({
            "error": "Decision must be verified or rejected."
        }), 400

    with get_connection() as connection:
        hazard = connection.execute(
            "SELECT id FROM hazards WHERE id = ?",
            (hazard_id,)
        ).fetchone()

        if hazard is None:
            return jsonify({"error": "Hazard not found."}), 404

        connection.execute(
            """
            UPDATE hazards
            SET verification_status = ?,
                updated_at = CURRENT_TIMESTAMP
            WHERE id = ?
            """,
            (decision, hazard_id)
        )

        connection.execute(
            """
            INSERT INTO reviews (
                hazard_id,
                decision,
                reviewer_notes
            )
            VALUES (?, ?, ?)
            """,
            (hazard_id, decision, notes)
        )

    return jsonify({
        "success": True,
        "hazard_id": hazard_id,
        "verification_status": decision
    })


@app.route("/api/reports", methods=["GET"])
def get_reports():
    with get_connection() as connection:
        rows = connection.execute(
            "SELECT * FROM reports ORDER BY created_at DESC"
        ).fetchall()

    return jsonify({
        "reports": [dict(row) for row in rows]
    })


@app.route("/api/reports", methods=["POST"])
def create_report():
    data = request.get_json(silent=True) or {}

    description = str(data.get("description", "")).strip()
    reporter_type = str(data.get("reporter_type", "community")).strip()

    if not description:
        return jsonify({
            "error": "Please provide a report description."
        }), 400

    try:
        latitude = float(data["latitude"])
        longitude = float(data["longitude"])
    except (KeyError, TypeError, ValueError):
        return jsonify({
            "error": "Valid latitude and longitude are required."
        }), 400

    if not (-90 <= latitude <= 90 and -180 <= longitude <= 180):
        return jsonify({"error": "Coordinates are out of range."}), 400

    hazard_id = data.get("hazard_id")

    with get_connection() as connection:
        cursor = connection.execute(
            """
            INSERT INTO reports (
                hazard_id,
                reporter_type,
                description,
                latitude,
                longitude,
                status
            )
            VALUES (?, ?, ?, ?, ?, 'pending')
            """,
            (
                hazard_id,
                reporter_type,
                description,
                latitude,
                longitude
            )
        )

        report_id = cursor.lastrowid

    return jsonify({
        "success": True,
        "report_id": report_id,
        "status": "pending"
    }), 201


if __name__ == "__main__":
    import os

    app.run(
        host="0.0.0.0",
        port=int(os.environ.get("PORT", 10000)),
        debug=False
    )