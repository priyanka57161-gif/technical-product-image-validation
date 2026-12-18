
# Technical Product Image & Data Validation System

## Project Overview
A Python-based project designed to validate technical product images against product records and improve image quality through automated image processing.

## Key Features
- Product ID and image filename validation.
- Missing product image detection.
- Image format verification.
- Image resolution validation.
- Product image resizing and optimization.
- Automated CSV validation reports.
- Unit testing and CI/CD integration.

## Technologies Used
- Python
- Pandas
- Pillow (PIL)
- CSV
- GitHub Actions
- Unit Testing

## Project Structure
- image_validator.py - Validates product images.
- image_optimizer.py - Resizes and optimizes images.
- products.csv - Sample product dataset.
- test_validator.py - Unit tests.
- requirements.txt - Project dependencies.
- .github/workflows/ - Automated testing workflow.

## How to Run

Install dependencies:

pip install -r requirements.txt

Run image validation:

python image_validator.py

Run image optimization:

python image_optimizer.py

Run tests:

python -m unittest test_validator.py -v

## Output
Generates a CSV report containing product IDs, image names, validation status and details.

## Objective
To improve product image accuracy, consistency, quality validation and digital asset organization.
