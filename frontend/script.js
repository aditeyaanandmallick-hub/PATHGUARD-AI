
"use strict";

const elements = {
    hazardCount: document.getElementById("hazard-count"),
    reportCount: document.getElementById("report-count"),
    alertCount: document.getElementById("alert-count"),
    mediaInput: document.getElementById("media-input"),
    fileName: document.getElementById("file-name"),
    analyseButton: document.getElementById("analyse-button"),
    analysisResult: document.getElementById("analysis-result"),
    reportForm: document.getElementById("report-form"),
    reportStatus: document.getElementById("report-status"),
    latitude: document.getElementById("report-latitude"),
    longitude: document.getElementById("report-longitude"),
    locateButton: document.getElementById("locate-report"),
    hazardList: document.getElementById("hazard-list"),
    uploadArea: document.getElementById("upload-area")
};

let selectedFile = null;
let hazardMap = null;
let hazardLayer = null;

async function loadDashboard() {
    try {
        const response = await fetch("/api/dashboard");
        if (!response.ok) throw new Error("Dashboard unavailable");

        const data = await response.json();

        elements.hazardCount.textContent =
            data.verified_hazards ?? data.hazards ?? 0;
        elements.reportCount.textContent = data.reports ?? 0;
        elements.alertCount.textContent = data.alerts ?? 0;
    } catch (error) {
        console.error("Dashboard:", error);
    }
}

function showMessage(message) {
    const container = elements.analysisResult;
    container.replaceChildren();

    const paragraph = document.createElement("p");
    paragraph.textContent = message;
    container.appendChild(paragraph);
    container.style.display = "block";
}

function displayAnalysis(result) {
    const container = elements.analysisResult;
    container.replaceChildren();

    const detections = result.detections || [];

    const heading = document.createElement("h3");
    heading.textContent = "Road Scene Analysis";

    const summary = document.createElement("p");
    summary.textContent =
        `${detections.length} objects detected · ` +
        `${result.width ?? result.image_width ?? "—"} × ` +
        `${result.height ?? result.image_height ?? "—"} image`;

    container.append(heading, summary);

    const imageUrl = result.output_url || result.annotated_image;

    if (imageUrl) {
        const image = document.createElement("img");
        image.src = imageUrl;
        image.alt = "AI-annotated road scene";
        image.className = "analysis-image";
        container.appendChild(image);
    }

    const breakdownHeading = document.createElement("h4");
    breakdownHeading.textContent = "Detection Breakdown";
    container.appendChild(breakdownHeading);

    const counts = {};

    detections.forEach(item => {
        counts[item.label] = (counts[item.label] || 0) + 1;
    });

    const list = document.createElement("ul");

    if (Object.keys(counts).length === 0) {
        const item = document.createElement("li");
        item.textContent = "No objects detected.";
        list.appendChild(item);
    } else {
        Object.entries(counts).forEach(([label, count]) => {
            const item = document.createElement("li");
            item.textContent = `${label}: ${count}`;
            list.appendChild(item);
        });
    }

    container.appendChild(list);
    container.style.display = "block";
}

elements.mediaInput.addEventListener("change", event => {
    selectedFile = event.target.files[0] || null;
    elements.fileName.textContent = selectedFile
        ? selectedFile.name
        : "No file selected";
});

elements.analyseButton.addEventListener("click", async () => {
    if (!selectedFile) {
        showMessage("Please select a road image first.");
        return;
    }

    const formData = new FormData();
    formData.append("media", selectedFile);

    elements.analyseButton.disabled = true;
    elements.analyseButton.textContent = "Analysing...";

    showMessage("AI engine is analysing the road scene...");

    try {
        const response = await fetch("/api/analyze", {
            method: "POST",
            body: formData
        });

        const result = await response.json();

        if (!response.ok) {
            throw new Error(result.error || "Analysis failed.");
        }

        displayAnalysis(result);
    } catch (error) {
        showMessage(error.message);
    } finally {
        elements.analyseButton.disabled = false;
        elements.analyseButton.innerHTML = 'Start Analysis <span>→</span>';
    }
});

function initializeMap() {
    const mapElement = document.getElementById("hazard-map");

    if (!mapElement || typeof L === "undefined") {
        if (mapElement) {
            mapElement.textContent = "Map service is unavailable. Check your internet connection.";
        }
        return;
    }

    hazardMap = L.map("hazard-map").setView([20.5937, 78.9629], 5);

    L.tileLayer("https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png", {
        maxZoom: 19,
        attribution: "&copy; OpenStreetMap contributors"
    }).addTo(hazardMap);

    hazardLayer = L.layerGroup().addTo(hazardMap);

    hazardMap.on("click", event => {
        elements.latitude.value = event.latlng.lat.toFixed(6);
        elements.longitude.value = event.latlng.lng.toFixed(6);
    });

    setTimeout(() => hazardMap.invalidateSize(), 300);
    loadHazards();
}

async function loadHazards() {
    try {
        const response = await fetch("/api/hazards");
        if (!response.ok) throw new Error("Hazards unavailable");

        const data = await response.json();
        const hazards = (data.hazards || []).filter(
            hazard => hazard.verification_status === "verified"
        );

        hazardLayer.clearLayers();
        elements.hazardList.replaceChildren();

        if (hazards.length === 0) {
            const empty = document.createElement("div");
            empty.className = "empty-state";
            empty.textContent = "No verified hazards are currently registered.";
            elements.hazardList.appendChild(empty);
            return;
        }

        hazards.forEach(hazard => {
            const latitude = Number(hazard.latitude);
            const longitude = Number(hazard.longitude);

            if (Number.isFinite(latitude) && Number.isFinite(longitude)) {
                L.marker([latitude, longitude])
                    .addTo(hazardLayer)
                    .bindPopup(
                        `<strong>${escapeHTML(hazard.title)}</strong><br>${escapeHTML(hazard.hazard_type)}`
                    );
            }

            const card = document.createElement("article");
            card.className = "hazard-item";

            const title = document.createElement("h4");
            title.textContent = hazard.title;

            const description = document.createElement("p");
            description.textContent = hazard.description || hazard.hazard_type;

            const meta = document.createElement("div");
            meta.className = "hazard-meta";

            const severity = document.createElement("span");
            severity.textContent = `SEVERITY: ${hazard.severity}`;

            const status = document.createElement("span");
            status.textContent = "✓ VERIFIED";

            meta.append(severity, status);
            card.append(title, description, meta);
            elements.hazardList.appendChild(card);
        });
    } catch (error) {
        console.error("Hazard network:", error);
        elements.hazardList.textContent = "Unable to load the hazard network.";
    }
}

function escapeHTML(value) {
    return String(value ?? "").replace(/[&<>"']/g, character => ({
        "&": "&amp;",
        "<": "&lt;",
        ">": "&gt;",
        '"': "&quot;",
        "'": "&#039;"
    })[character]);
}

elements.reportForm.addEventListener("submit", async event => {
    event.preventDefault();

    const description = document.getElementById("report-description").value.trim();
    const reporterType = document.getElementById("reporter-type").value;

    if (!description || !elements.latitude.value || !elements.longitude.value) {
        elements.reportStatus.textContent = "Complete the description and coordinates.";
        return;
    }

    const payload = {
        description,
        reporter_type: reporterType,
        latitude: elements.latitude.value,
        longitude: elements.longitude.value
    };

    const submitButton = elements.reportForm.querySelector('button[type="submit"]');
    submitButton.disabled = true;
    elements.reportStatus.textContent = "Submitting report...";

    try {
        const response = await fetch("/api/reports", {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify(payload)
        });

        const result = await response.json();

        if (!response.ok) {
            throw new Error(result.error || "Report submission failed.");
        }

        elements.reportStatus.textContent =
            "Report submitted successfully. It is awaiting verification.";

        elements.reportForm.reset();
        await loadDashboard();
    } catch (error) {
        elements.reportStatus.textContent = error.message;
    } finally {
        submitButton.disabled = false;
    }
});

elements.locateButton.addEventListener("click", () => {
    if (!navigator.geolocation) {
        elements.reportStatus.textContent = "Location is not supported by this browser.";
        return;
    }

    elements.reportStatus.textContent = "Getting your location...";

    navigator.geolocation.getCurrentPosition(
        position => {
            elements.latitude.value = position.coords.latitude.toFixed(6);
            elements.longitude.value = position.coords.longitude.toFixed(6);
            elements.reportStatus.textContent = "Location added.";
        },
        () => {
            elements.reportStatus.textContent = "Location unavailable. Enter coordinates manually.";
        },
        { enableHighAccuracy: true, timeout: 10000 }
    );
});

elements.uploadArea.addEventListener("dragover", event => {
    event.preventDefault();
    elements.uploadArea.classList.add("drag-over");
});

elements.uploadArea.addEventListener("dragleave", () => {
    elements.uploadArea.classList.remove("drag-over");
});

elements.uploadArea.addEventListener("drop", event => {
    event.preventDefault();
    elements.uploadArea.classList.remove("drag-over");

    const file = event.dataTransfer.files[0];

    if (file && ["image/jpeg", "image/png"].includes(file.type)) {
        selectedFile = file;
        elements.mediaInput.files = event.dataTransfer.files;
        elements.fileName.textContent = file.name;
    } else {
        showMessage("Please choose a JPG or PNG image.");
    }
});

document.addEventListener("DOMContentLoaded", () => {
    loadDashboard();
    initializeMap();
});
