# Testing and Validation

## 1. Overview

PATHGUARD AI is a software-based road-safety prototype designed to identify road users in uploaded road-scene images, maintain a registry of verified hazards, and support location-based road-safety awareness.

Testing focuses on application functionality, AI detection integration, data handling, and the reliability of the prototype workflow.

## 2. Environment Validation

The development environment was configured and checked using:

- Python 3.12.8
- Flask
- OpenCV
- Ultralytics YOLO
- NumPy
- Pillow
- SQLite
- Visual Studio Code

The required Python dependencies were installed successfully in a dedicated virtual environment.

## 3. AI Detection Testing

The prototype integrates two detection models:

- **UVH-26-MV-YOLOv11-S:** Used for vehicle detection and classification.
- **YOLOv8n:** Used separately for pedestrian detection.

The combined detection pipeline was tested using road-scene images.

Observed validation outcomes:

- Vehicle detection executed successfully.
- Pedestrian detection was successfully integrated.
- Three-wheeler classification was tested successfully.
- Annotated output images were generated.
- Detection labels and confidence values were returned by the AI pipeline.

The tests demonstrate successful model integration. They do not establish field-level accuracy or guarantee detection in every road condition.

## 4. Image Processing Validation

Image-processing checks included:

- Confirming that uploaded image files could be accessed.
- Validating image readability.
- Correctly reading image dimensions.
- Converting images into a compatible processing format.
- Saving annotated detection results.

An initial image-reading issue was resolved, and subsequent image processing completed successfully.

## 5. Application Validation

The application was checked for the following core functions:

| Component | Validation focus |
|---|---|
| Web interface | Page loading and visual rendering |
| AI analysis | Image upload and detection response |
| Detection output | Labels, confidence values and annotated image |
| Hazard registry | Hazard retrieval and storage |
| Verification workflow | Recording review decisions |
| Community reports | Report submission and pending status |
| Dashboard | Displaying available system statistics |
| Map | Displaying verified hazard records |

## 6. Safety and Data Validation

The prototype follows a verification-based hazard workflow:

1. AI analysis produces detection evidence.
2. Potential hazards are reviewed before being treated as verified.
3. Pending community reports are kept separate from verified hazards.
4. Only verified hazards are intended to appear in the public hazard map.

AI detections alone should not be interpreted as confirmed accidents or near-misses.

## 7. Current Limitations

The prototype has not yet undergone controlled field trials or independent performance evaluation.

The following capabilities require further development and validation:

- Real-time video-stream analysis.
- Reliable near-miss and conflict prediction.
- Background location monitoring and proximity alerts.
- Authentication and role-based reviewer access.
- Large-scale duplicate-report detection.
- Field validation across different lighting, weather and road conditions.
- Measurement of actual changes in road-user behaviour or accident risk.

## 8. Future Testing Plan

Future validation should include:

- Testing on a diverse, independently labelled road-scene dataset.
- Measuring precision, recall and class-wise detection performance.
- Evaluating false positives and missed detections.
- Testing the application under different network and device conditions.
- Conducting supervised pilot studies at selected road locations.
- Evaluating location accuracy and warning relevance.
- Measuring changes before and after verified safety interventions.

## 9. Conclusion

Initial development testing confirms that the core software environment, dual-model AI detection pipeline, image-processing workflow and web application have been integrated into a functional prototype.

Further dataset evaluation, security improvements and real-world pilot testing are necessary before PATHGUARD AI can be considered suitable for operational road-safety deployment.