import unittest
from app import get_response


class TestApplication(unittest.TestCase):

    def test_homepage(self):
        status, message = get_response("/")

        self.assertEqual(status, 200)
        self.assertEqual(message, "Welcome to DevOps Project!")

    def test_health(self):
        status, message = get_response("/health")

        self.assertEqual(status, 200)
        self.assertEqual(message, "healthy")

    def test_missing_page(self):
        status, message = get_response("/missing")

        self.assertEqual(status, 404)


if __name__ == "__main__":
    unittest.main()