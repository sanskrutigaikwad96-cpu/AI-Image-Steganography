import unittest

from PIL import Image

from core.attacks import apply_attack


class AttackTests(unittest.TestCase):
    def test_brightness_attack_returns_modified_image(self):
        image = Image.new("RGB", (32, 32), color=(10, 20, 30))

        result = apply_attack(image, "brightness", 2)

        self.assertIsInstance(result, Image.Image)
        self.assertEqual(result.size, image.size)
        self.assertEqual(result.mode, "RGB")

        original_pixels = list(image.getdata())
        modified_pixels = list(result.getdata())
        self.assertNotEqual(original_pixels[0], modified_pixels[0])


if __name__ == "__main__":
    unittest.main()
