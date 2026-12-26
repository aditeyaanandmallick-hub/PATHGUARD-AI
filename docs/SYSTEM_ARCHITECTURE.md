# PATHGUARD AI
## System Architecture

### 1. Architecture Overview

PATHGUARD AI follows a modular client-server architecture. The frontend communicates with a Flask backend through HTTP APIs. The backend coordinates computer-vision inference, database operations, image storage and hazard information.

### 2. Architecture Components

**Frontend Layer**
- HTML provides the application structure.
- CSS provides responsive styling.
- JavaScript manages user interactions and API communication.
- Leaflet displays geographic hazard information.
- OpenStreetMap provides map tiles.

**Application Layer**
- Flask manages application routes.
- REST-style API endpoints process requests.
- Input validation handles uploaded images and report data.
- Configuration settings manage application paths and limits.

**AI Processing Layer**
- The IISc UVH-26 YOLO model detects vehicle categories.
- YOLOv8n detects pedestrians.
- OpenCV processes and annotates detection results.
- Detection outputs include object labels, confidence values and bounding-box coordinates.

**Data Layer**
- SQLite stores hazards, reports, reviews and alerts.
- Uploaded images are stored in the data directory.
- Annotated analysis images are stored separately in the output directory.

### 3. Processing Workflow

1. The frontend receives a road image from the user.
2. The image is submitted to the Flask analysis endpoint.
3. The backend validates and stores the uploaded file.
4. The AI detection module processes the image.
5. Detection results are returned to the frontend.
6. The frontend displays the annotated image and detection summary.

### 4. Hazard Reporting Workflow

1. A user enters a hazard description.
2. Geographic coordinates are selected manually or through browser geolocation.
3. The report is submitted to the backend.
4. The backend validates and stores the report.
5. The report remains pending until reviewed.
6. Verified hazards are retrieved and displayed on the map.

### 5. Database Design

**Hazards**
- Hazard identifier
- Title
- Hazard category
- Description
- Latitude and longitude
- Severity
- Verification status
- Confidence and evidence reference
- Creation and update timestamps

**Reports**
- Report identifier
- Associated hazard identifier
- Reporter type
- Description
- Geographic coordinates
- Review status
- Creation timestamp

**Reviews**
- Review identifier
- Hazard identifier
- Review decision
- Reviewer notes
- Creation timestamp

**Alerts**
- Alert identifier
- Associated hazard identifier
- User mode
- Distance information
- Creation timestamp

### 6. API Structure

| Endpoint | Method | Purpose |
|---|---|---|
| `/` | GET | Serve application interface |
| `/api/health` | GET | Check backend availability |
| `/api/dashboard` | GET | Retrieve dashboard statistics |
| `/api/analyze` | POST | Analyse uploaded image |
| `/api/hazards` | GET | Retrieve hazard records |
| `/api/hazards` | POST | Create hazard record |
| `/api/hazards/<id>/review` | POST | Record hazard review |
| `/api/reports` | GET | Retrieve reports |
| `/api/reports` | POST | Submit community report |
| `/outputs/<filename>` | GET | Retrieve annotated image |

### 7. AI Detection Design

The system uses two complementary detection models.

**Vehicle Detection:** The IISc UVH-26 model identifies vehicle categories, including two-wheelers, three-wheelers, cars, buses and trucks.

**Pedestrian Detection:** YOLOv8n independently detects people in road-scene images.

The outputs are combined into a unified detection list containing labels, confidence values and bounding-box coordinates.

### 8. Deployment Architecture

The current prototype runs locally using Flask.

A future deployment can use:
- A production WSGI server.
- A hosted application backend.
- Managed database infrastructure.
- Secure image storage.
- Authenticated user and reviewer accounts.
- HTTPS communication.

### 9. Security Considerations

Before public deployment, the system requires:
- Authentication and authorization.
- Protected reviewer operations.
- Secure handling of uploaded files.
- Production configuration with debug mode disabled.
- Rate limiting and input validation.
- Privacy-conscious handling of location information.

### 10. Future Architecture Extensions

Future modules can introduce validated proximity alerts, improved risk assessment, duplicate-report detection, authority dashboards and intervention monitoring.

These extensions require additional implementation, testing and field validation.