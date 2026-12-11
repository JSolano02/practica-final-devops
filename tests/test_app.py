import unittest
from app import app


class AppTests(unittest.TestCase):
    def setUp(self):
        app.config['TESTING'] = True
        self.client = app.test_client()

    def test_home(self):
        response = self.client.get('/')
        self.assertEqual(response.status_code, 200)
        self.assertIn('¡Hola, Mundo!', response.get_data(as_text=True))

    def test_student_identity(self):
        with self.client.get('/') as response:
            html = response.get_data(as_text=True)
            self.assertIn('Joan Solano', html)
            self.assertIn('2024-2198', html)

    def test_health(self):
        response = self.client.get('/health')
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.get_json(), {
            'status': 'ok', 'service': 'practica-final-devops', 'version': '1.0.0'
        })

    def test_css(self):
        with self.client.get('/static/styles.css') as response:
            self.assertEqual(response.status_code, 200)
            self.assertIn('text/css', response.content_type)


if __name__ == '__main__':
    unittest.main()
