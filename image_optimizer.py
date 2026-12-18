import os
from PIL import Image

INPUT_FOLDER = "product_images"
OUTPUT_FOLDER = "optimized_images"

os.makedirs(OUTPUT_FOLDER, exist_ok=True)

def optimize_images():
    if not os.path.exists(INPUT_FOLDER):
        print("Product image folder not found.")
        return

    for filename in os.listdir(INPUT_FOLDER):
        path = os.path.join(INPUT_FOLDER, filename)

        try:
            with Image.open(path) as img:
                img.thumbnail((800, 800))

                if img.mode not in ("RGB", "L"):
                    img = img.convert("RGB")

                output_path = os.path.join(
                    OUTPUT_FOLDER,
                    os.path.splitext(filename)[0] + ".jpg"
                )

                img.save(output_path, "JPEG", optimize=True, quality=85)
                print(f"Optimized: {filename}")

        except Exception as error:
            print(f"Skipped {filename}: {error}")

if __name__ == "__main__":
    optimize_images()
  
