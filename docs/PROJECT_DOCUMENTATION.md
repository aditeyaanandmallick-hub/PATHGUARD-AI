# PATHGUARD AI
## Proactive Road Safety Network

### 1. Project Overview

PATHGUARD AI is an AI-powered road safety platform designed to improve awareness of road hazards, particularly for pedestrians and two-wheeler riders.

The platform combines computer vision, community-generated hazard reports, location-based hazard information and a verified hazard network to support proactive road-safety awareness.

### 2. Problem Statement

Pedestrians and two-wheeler riders face road-safety risks from unsafe road conditions, complex traffic environments and insufficient awareness of local hazards.

Road-safety information is often fragmented. A platform that combines road-scene intelligence with community reporting and verified geographic hazard information can help make relevant safety information more accessible.

### 3. Proposed Solution

PATHGUARD AI provides an integrated software-based road-safety platform through four main capabilities:

- **AI Road-Scene Analysis:** Computer vision identifies vehicles and pedestrians in uploaded road images.
- **Community Reporting:** Users can submit descriptions and geographic coordinates of potential hazards.
- **Verified Hazard Network:** Reviewed hazards can be published to a geographic network.
- **Safety Intelligence Dashboard:** A central interface displays hazard, report and alert statistics.

### 4. Technology Stack

| Component | Technology |
|---|---|
| Backend | Python, Flask |
| Computer Vision | Ultralytics YOLO, OpenCV |
| Vehicle Detection | IISc UVH-26 YOLO model |
| Pedestrian Detection | YOLOv8n |
| Database | SQLite |
| Frontend | HTML, CSS, JavaScript |
| Interactive Maps | Leaflet |
| Map Data | OpenStreetMap |
| Configuration | Python dotenv |

### 5. Prototype Features

The current prototype includes:

1. Road-image upload and AI analysis.
2. Vehicle and pedestrian detection.
3. Annotated image generation.
4. Detection breakdown by object category.
5. Community hazard-report submission.
6. Geographic coordinate selection.
7. Verified hazard map.
8. Dashboard statistics.
9. Responsive web interface.

### 6. System Workflow

The platform follows this workflow:

1. A road image is uploaded.
2. AI models analyse the image.
3. Detected road users are displayed with annotated visual evidence.
4. Community members can submit potential hazard reports.
5. Reports and hazards can undergo verification.
6. Verified hazards are displayed on the hazard network.
7. The dashboard presents the available safety information.

### 7. Innovation

The key innovation is the integration of multiple road-safety information sources into one workflow.

Instead of treating computer vision, community reporting and geographic hazard information as separate functions, PATHGUARD AI brings them together into a shared road-safety intelligence platform.

The proposed system can be extended towards proactive location-based warnings and road-risk intervention monitoring.

### 8. Intended Users

- Pedestrians.
- Two-wheeler riders.
- Community road-safety groups.
- Road-safety researchers.
- Local authorities and urban planners.

### 9. Expected Impact

PATHGUARD AI aims to:

- Improve awareness of potentially hazardous road conditions.
- Make road-user information easier to access.
- Support community participation in identifying hazards.
- Help identify locations that may require road-safety interventions.
- Provide a foundation for future location-aware safety services.

### 10. Limitations and Future Development

The current prototype uses uploaded images rather than continuous live road monitoring.

Future development areas include:

- Mobile-first progressive web application.
- Simulated and subsequently validated proximity-warning functionality.
- Improved hazard verification and duplicate-report handling.
- Road-risk analysis using additional datasets.
- Authority dashboards and intervention tracking.
- Field testing and real-world validation.

The system is intended as a road-safety awareness and decision-support platform, not a replacement for driver attention, road regulations or emergency services.

### 11. Conclusion

PATHGUARD AI demonstrates how artificial intelligence, geographic information and community participation can be combined to support proactive road safety.

Its modular, software-based architecture provides a foundation for future pilot deployment, validation and expansion.