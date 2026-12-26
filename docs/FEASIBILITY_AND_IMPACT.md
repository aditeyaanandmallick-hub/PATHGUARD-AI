# Feasibility and Expected Impact

## 1. Project Feasibility

PATHGUARD AI is designed as a software-first road-safety platform. Its initial prototype uses existing computer-vision models, a lightweight web application and a local database.

The approach avoids requiring specialised roadside hardware for the initial demonstration, making development and testing more accessible.

### Technical Feasibility

The current prototype uses:

- Python for application logic.
- Flask for backend services.
- YOLO-based models for road-user detection.
- OpenCV and Pillow for image processing.
- SQLite for structured data storage.
- HTML, CSS and JavaScript for the user interface.
- A map interface for displaying verified hazard locations.

These technologies provide a practical foundation for developing and demonstrating the proposed workflow.

### Operational Feasibility

The initial system can be demonstrated using uploaded road-scene images, manually reviewed hazard records, community reports and location-based map data.

A controlled pilot could begin at selected road locations where pedestrian and two-wheeler safety concerns have been identified.

## 2. Cost and Resource Considerations

The prototype is designed to minimise initial infrastructure requirements.

| Resource | Initial approach |
|---|---|
| Development hardware | Existing computer |
| AI processing | Existing computer and pretrained models |
| Backend | Python and Flask |
| Database | SQLite |
| User interface | Web technologies |
| Map display | OpenStreetMap-based integration |
| Road-scene evidence | Test images and authorised pilot data |

A larger deployment would require additional infrastructure, hosting, security controls, maintenance and operational support.

## 3. Expected Road-Safety Impact

PATHGUARD AI aims to support safer road use through better identification, verification and communication of location-specific hazards.

### Pedestrians

The platform is intended to help identify locations with potential pedestrian-safety concerns and make verified hazard information easier to access.

### Two-Wheeler Riders

Verified information about hazardous road locations could help riders become more aware of risks along their journeys.

### Communities

Community reporting can provide a structured way to communicate local road-safety concerns.

### Road Authorities

A consolidated hazard registry could help authorities identify recurring concerns and prioritise locations for inspection and possible intervention.

## 4. Innovation and Differentiation

The central innovation is the connected workflow:

**AI-assisted evidence → Human verification → Location-based hazard intelligence → Proactive safety awareness → Intervention evaluation**

Instead of treating object detection as the final outcome, PATHGUARD AI proposes a process that connects AI analysis with verified location information and future safety interventions.

The system also separates AI-generated evidence from verified hazards to reduce the risk of presenting uncertain detections as established facts.

## 5. Scalability

The architecture can be extended gradually:

- Expand the road-user detection pipeline.
- Introduce video-based analysis after validation.
- Improve geographic hazard clustering.
- Add secure authority and reviewer accounts.
- Support additional communities and road locations.
- Integrate validated proximity-warning capabilities.
- Develop intervention monitoring and reporting.

Expansion should be based on measured performance and controlled pilot results.

## 6. Risks and Mitigation

| Potential risk | Proposed mitigation |
|---|---|
| Incorrect AI detections | Human review and validation |
| Incomplete community reports | Structured reporting and review |
| Duplicate hazard records | Future geographic and similarity-based deduplication |
| Inaccurate location information | Location validation |
| Misleading safety warnings | Clearly communicate uncertainty and limitations |
| Sensitive location data | Data minimisation and access controls |
| Model performance variation | Testing across diverse road conditions |

## 7. Pilot Implementation Plan

A proposed pilot can follow four stages:

1. **Preparation:** Select a limited study area and establish data collection and review procedures.
2. **Initial deployment:** Collect authorised road-scene evidence and community reports.
3. **Verification:** Review candidate hazards and maintain a verified location registry.
4. **Evaluation:** Assess detection performance, report quality, warning relevance and opportunities for road-safety interventions.

The pilot should be conducted with appropriate permissions and oversight.

## 8. Long-Term Vision

PATHGUARD AI aims to evolve into a scalable, community-supported road-safety intelligence network.

By connecting AI-assisted road-scene analysis, human verification, geographic hazard information and measurable interventions, the platform seeks to support more informed road-safety decisions.

Its long-term value will depend on reliable data, transparent verification, responsible location handling and demonstrated effectiveness in real-world conditions.