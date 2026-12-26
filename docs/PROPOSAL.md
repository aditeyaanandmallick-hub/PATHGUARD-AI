# PATHGUARD AI
## Proactive Road Safety Network

### 1. Selected Challenge Theme

**Two-Wheeler Rider and Pedestrian Safety**

PATHGUARD AI addresses road-safety challenges affecting pedestrians and two-wheeler riders through AI-assisted road-scene analysis, human-verified hazard intelligence and proactive safety awareness.

### 2. Problem Statement

Pedestrians and two-wheeler riders are among the road users who need reliable information about potential hazards in their surroundings.

Road-safety concerns may include unsafe road-user interactions, hazardous road locations and recurring risks that are difficult for communities to communicate systematically.

Existing information can be fragmented across individual observations and reports. Without a structured process for collecting, reviewing and locating this information, potential hazards may remain difficult to identify and prioritise.

There is a need for an accessible approach that connects road-scene intelligence with verified, location-specific safety information.

### 3. Target Road Users and Locations

**Primary users**
- Pedestrians.
- Two-wheeler riders.

**Supporting users**
- Community members submitting road-safety reports.
- Reviewers responsible for checking reported hazards.
- Road authorities and safety planners.

**Proposed pilot locations**

The initial pilot could focus on selected urban road sections, pedestrian crossings, junctions and locations with recurring pedestrian or two-wheeler safety concerns.

Specific locations would be selected through local assessment and appropriate permissions.

### 4. Proposed Solution

PATHGUARD AI is a software-based road-safety platform that connects AI-assisted road-scene analysis with human verification and geographic hazard intelligence.

Its workflow consists of five stages:

**Stage 1 — AI Road-Scene Analysis**

Users upload road-scene images. The system uses complementary computer-vision models to identify vehicles and pedestrians and generates annotated evidence.

**Stage 2 — Human Review**

Potential safety concerns can be reviewed before being treated as verified hazards. This helps distinguish model-generated detections from confirmed hazard records.

**Stage 3 — Verified Hazard Intelligence**

Reviewed hazard information is stored with geographic coordinates, descriptions and severity classifications.

**Stage 4 — Geographic Awareness**

Verified hazards can be displayed on an interactive map. Community reports provide an additional channel for communicating local road-safety concerns.

**Stage 5 — Future Proactive Safety Support**

The architecture is intended to support validated location-based warnings and intervention monitoring in future development stages.

### 5. Technical Approach

The current prototype combines:

| Component | Technology | Purpose |
|---|---|---|
| Backend | Python and Flask | Application services and APIs |
| Vehicle detection | UVH-26-MV-YOLOv11-S | Vehicle identification and classification |
| Pedestrian detection | YOLOv8n | Pedestrian identification |
| Image processing | OpenCV and Pillow | Image handling and annotation |
| Database | SQLite | Hazard, report and review records |
| Frontend | HTML, CSS and JavaScript | User interface |
| Map | Leaflet and OpenStreetMap | Geographic hazard display |

The two detection models complement each other because the selected vehicle model does not include a pedestrian category.

### 6. Novelty and Innovation

The central innovation is the connected road-safety workflow:

**AI-assisted evidence → Human verification → Trusted hazard intelligence → Proactive awareness → Intervention evaluation**

The project goes beyond displaying object-detection results by proposing a structured way to convert road-scene evidence and community observations into reviewed, location-specific hazard information.

A key design principle is that AI detections and community reports are not automatically treated as verified hazards.

### 7. Expected Road-Safety Impact

**For pedestrians:** Improved access to information about verified road-safety concerns.

**For two-wheeler riders:** Greater awareness of known hazardous locations.

**For communities:** A structured channel for submitting local road-safety reports.

**For authorities:** A consolidated geographic view that could support inspection and intervention prioritisation.

The long-term objective is to support more informed road-safety decisions. Actual reductions in accidents or injuries would need to be established through controlled field evaluation.

### 8. Proof of Concept

The current software prototype demonstrates:

- AI-based vehicle detection and classification.
- Separate pedestrian detection.
- Annotated image generation.
- Community hazard reporting.
- Storage of hazard and review records.
- Pending and verified hazard status.
- Interactive mapping of verified hazards.
- Dashboard statistics.

The prototype uses uploaded road-scene images and a local database. It demonstrates the core software workflow without requiring dedicated roadside hardware.

### 9. Feasibility and Implementation

The initial implementation uses accessible software technologies and pretrained computer-vision models.

A proposed pilot can be conducted in a limited study area through:

1. Selecting locations with identified pedestrian and two-wheeler safety concerns.
2. Collecting authorised road-scene evidence.
3. Analysing images and reviewing potential hazards.
4. Maintaining verified location-based records.
5. Evaluating data quality and opportunities for intervention.

Future deployment would require security improvements, model evaluation, operational permissions and field validation.

### 10. Limitations and Future Development

The current prototype does not claim to provide certified real-time collision avoidance or validated near-miss prediction.

Future work includes:

- Video-based road-scene analysis.
- Improved road-user interaction and conflict assessment.
- Secure reviewer and authority accounts.
- More advanced duplicate-report detection.
- Validated proximity-warning capabilities.
- Pilot studies and measurable intervention evaluation.

### 11. Conclusion

PATHGUARD AI proposes a practical, software-first approach to proactive road safety.

By connecting AI-assisted road-scene analysis, human verification, community reporting and geographic hazard intelligence, the project aims to make road-safety information more structured, accessible and actionable.

**PATHGUARD AI — Turning road-scene intelligence into proactive safety awareness.**