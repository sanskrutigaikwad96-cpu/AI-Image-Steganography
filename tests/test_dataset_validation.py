import unittest

from ai.dataset import validate_dataset_dirs


class DatasetValidationTests(unittest.TestCase):
    def test_validate_dataset_dirs_reports_missing_paths(self):
        with self.assertRaises(FileNotFoundError) as ctx:
            validate_dataset_dirs("missing/train", "missing/validation", "missing/test")

        message = str(ctx.exception)
        self.assertIn("Generate the dataset first", message)
        self.assertIn("python generate_dataset.py", message)


if __name__ == "__main__":
    unittest.main()
