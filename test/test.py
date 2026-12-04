import unittest
from app import app


class TestApp(unittest.TestCase):
    def test_home(self):
        response = app.test_client().get("/")
        self.assertEqual(response.status_code, 200)
        self.assertIn(b"CI/CD Pipeline", response.data)

    def test_health(self):
        response = app.test_client().get("/health")
        self.assertEqual(response.get_json()["status"], "ok")


if __name__ == "__main__":
    unittest.main()