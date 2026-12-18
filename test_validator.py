import os
import tempfile
import unittest
import pandas as pd
from PIL import Image
from image_validator import validate_images, IMAGE_FOLDER, OUTPUT_FILE


class TestImageValidation(unittest.TestCase):

    def setUp(self):
        os.makedirs(IMAGE_FOLDER, exist_ok=True)

        self.test_image = os.path.join(
            IMAGE_FOLDER, "test.png"
        )

        Image.new("RGB", (200, 200)).save(self.test_image)

        self.temp_dir = tempfile.TemporaryDirectory()
        self.test_csv = os.path.join(
            self.temp_dir.name, "test_products.csv"
        )

        pd.DataFrame([{
            "product_id": "P001",
            "product_name": "Test Product",
            "part_number": "TEST-001",
            "image_name": "test.png"
        }]).to_csv(self.test_csv, index=False)

    def test_valid_image(self):
        validate_images(self.test_csv)

        report = pd.read_csv(OUTPUT_FILE)

        self.assertEqual(
            report.iloc[0]["status"], "Valid"
        )

    def tearDown(self):
        if os.path.exists(self.test_image):
            os.remove(self.test_image)

        if os.path.exists(OUTPUT_FILE):
            os.remove(OUTPUT_FILE)

        self.temp_dir.cleanup()


if __name__ == "__main__":
    unittest.main()
    
