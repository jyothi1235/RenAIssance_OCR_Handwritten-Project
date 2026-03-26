# RenAIssance Test II - Handwritten OCR Pipeline

## Objective
This project explores handwritten historical OCR for RenAIssance Test II using a baseline OCR pipeline and error analysis.

## Workflow
- PDF to image conversion
- preprocessing comparison
- whole-page OCR
- crop-based OCR
- line-level OCR
- CER evaluation

## Main Findings
- original and grayscale images performed better than thresholded images
- thresholding degraded handwriting strokes
- whole-page OCR failed on dense manuscript text
- crop-based and line-level OCR remained difficult
- high CER values indicate that this manuscript is challenging for direct baseline OCR

## Conclusion
The baseline OCR experiments show that the manuscript is difficult for direct TrOCR inference and motivate the need for a stronger VLM-centered approach for RenAIssance Test II.