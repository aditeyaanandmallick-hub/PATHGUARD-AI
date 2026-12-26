# PATHGUARD AI
### Proactive Road Safety Network

PATHGUARD AI is an AI-powered road-safety platform that analyses road-scene images, supports human verification of potential hazards, maintains a location-based hazard registry and promotes proactive road-safety awareness.

## Problem

Pedestrians and two-wheeler riders can face risks from hazardous road conditions and unsafe interactions with other road users. Road-safety information may be fragmented, difficult to verify or unavailable in a useful location-specific format.

## Proposed Solution

PATHGUARD AI connects AI-assisted road-scene analysis with human-reviewed hazard information.

The platform is designed around five stages:

1. **Analyse:** Detect vehicles and pedestrians in uploaded road-scene images.
2. **Review:** Support human assessment of potential safety concerns.
3. **Verify:** Maintain a distinction between pending and verified hazards.
4. **Locate:** Display verified hazard information on an interactive map.
5. **Inform:** Support community reporting and location-based safety awareness.

## Core Features

- AI-assisted vehicle detection and classification.
- Separate pedestrian detection.
- Annotated road-scene analysis results.
- Community hazard reporting.
- Pending and verified hazard records.
- Human review workflow.
- Interactive map of verified hazards.
- Dashboard with application statistics.

## Technology Stack

| Layer | Technology |
|---|---|
| Backend | Python, Flask |
| Vehicle detection | UVH-26-MV-YOLOv11-S |
| Pedestrian detection | YOLOv8n |
| Image processing | OpenCV, Pillow |
| Database | SQLite |
| Frontend | HTML, CSS, JavaScript |
| Map | Leaflet and OpenStreetMap |

## Project Structure

```text
PATHGUARD-AI/
│
├── ai_engine/
│   ├── detector.py
│   └── detector_backup.py
│
├── backend/
│   └── database.py
│
├── data/
│   ├── uploads/
│   └── outputs/
│
├── docs/
│   ├── PROJECT_DOCUMENTATION.md
│   ├── SYSTEM_ARCHITECTURE.md
│   ├── TESTING_AND_VALIDATION.md
│   └── FEASIBILITY_AND_IMPACT.md
│
├── frontend/
│   ├── index.html
│   ├── style.css
│   └── script.js
│
├── models/
│   └── UVH-26-MV-YOLOv11-S.pt
│
├── tests/
│
├── app.py
├── config.py
├── requirements.txt
├── .env.example
├── .gitignore
└── README.md
```

## Installation

### 1. Clone the repository

```bash
git clone YOUR_REPOSITORY_URL
```

### 2. Enter the project directory

```bash
cd PATHGUARD-AI
```

### 3. Create a virtual environment

```bash
py -3.12 -m venv .venv
```

### 4. Activate the environment

**Windows PowerShell:**

```powershell
.\.venv\Scripts\Activate.ps1
```

### 5. Install dependencies

```bash
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

### 6. Start the application

```bash
python app.py
```

Open the following address in your browser:

```text
http://127.0.0.1:5000
```

## AI Models

PATHGUARD AI uses two complementary detection models:

- **UVH-26-MV-YOLOv11-S:** Vehicle detection and classification using 14 vehicle categories.
- **YOLOv8n:** Separate pedestrian detection.

The models operate on uploaded images in the current prototype. Detection results are evidence for review, not confirmation of an accident or near-miss.

## Documentation

Additional project information is available in the `docs/` directory:

- `PROJECT_DOCUMENTATION.md` — Project overview and solution.
- `SYSTEM_ARCHITECTURE.md` — System components and workflow.
- `TESTING_AND_VALIDATION.md` — Testing and validation.
- `FEASIBILITY_AND_IMPACT.md` — Feasibility, impact and future development.

## Current Prototype Scope

The current implementation demonstrates image-based AI detection, image annotation, hazard records, review decisions, community reporting, dashboard statistics and verified-hazard mapping.

Real-time video analysis, validated near-miss prediction, background proximity alerts, secure multi-user authority access and field-tested intervention measurement remain future development objectives.

## Responsible Use

PATHGUARD AI is a prototype intended to support road-safety awareness and decision-making. It is not a certified collision-avoidance system and should not replace road-user judgement, traffic rules or professional road-safety assessments.

## Project Vision

**From road-scene intelligence to verified hazard awareness — building a more proactive approach to road safety.**