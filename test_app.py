import unittest
from app import app, db, Post

class CMSTestCase(unittest.TestCase):

    def setUp(self):
        self.app = app.test_client()
        with app.app_context():
            db.drop_all()
            db.create_all()

    def test_home_page(self):
        response = self.app.get('/')
        self.assertEqual(response.status_code, 200)

    def test_add_post(self):
        response = self.app.post('/add', data={
            'title': 'Test Title',
            'content': 'Test Content'
        }, follow_redirects=True)
        self.assertIn(b'Test Title', response.data)

if __name__ == '__main__':
    unittest.main()
