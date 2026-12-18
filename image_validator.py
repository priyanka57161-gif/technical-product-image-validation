import os
import pandas as pd
from PIL import Image

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
IMAGE_FOLDER = os.path.join(BASE_DIR, "product_images")
OUTPUT_FILE = os.path.join(BASE_DIR, "validation_report.csv")


def validate_images(csv_file):
    data = pd.read_csv(csv_file)
    results = []

    for _, row in data.iterrows():
        product_id = str(row["product_id"])
        image_name = str(row["image_name"])
        image_path = os.path.join(IMAGE_FOLDER, image_name)

        status = "Valid"
        details = "Image verified"

        if not os.path.exists(image_path):
            status = "Missing"
            details = "Product image not found"
        else:
            try:
                with Image.open(image_path) as img:
                    width, height = img.size

                    if width < 100 or height < 100:
                        status = "Invalid"
                        details = "Image resolution too low"
                    elif img.format not in ["JPEG", "PNG", "WEBP"]:
                        status = "Invalid"
                        details = "Unsupported image format"
                    else:
                        details = f"{img.format}, {width}x{height}"

            except Exception:
                status = "Invalid"
                details = "Unable to open image"

        results.append({
            "product_id": product_id,
            "image_name": image_name,
            "status": status,
            "details": details
        })

    pd.DataFrame(results).to_csv(OUTPUT_FILE, index=False)
    print(f"Validation completed. Report saved to {OUTPUT_FILE}")


if __name__ == "__main__":
    csv_path = os.path.join(BASE_DIR, "products.csv")
    validate_images(csv_path)
    
