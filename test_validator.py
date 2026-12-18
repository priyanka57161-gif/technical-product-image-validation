
import os
import unittest
import pandas as pd
from PIL import Image
from image_validator import validate_images

class TestImageValidation(unittest.TestCase):

    def setUp(self):
        os.makedirs("product_images", exist_ok=True)
        Image.new("RGB", (200, 200)).save(
            "product_images/test.png"
        )
        pd.DataFrame([{
            "product_id": "P001",
            "product_name": "Test Product",
            "part_number": "TEST-001",
            "image_name": "test.png"
        }]).to_csv("products.csv", index=False)

    def test_valid_image(self):
        validate_images("products.csv")
        report = pd.read_csv("validation_report.csv")
        self.assertEqual(report.iloc[0]["status"], "Valid")

    def tearDown(self):
        for path in [
            "product_images/test.png",
            "products.csv",
            "validation_report.csv"
        ]:
            if os.path.exists(path):
                os.remove(path)

if __name__ == "__main__":
    unittest.main()
  
