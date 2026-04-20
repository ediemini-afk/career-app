import unittest
import json
import app as flask_app

class TestSystemFlow(unittest.TestCase):

    def setUp(self):
        # Create the test client
        self.client = flask_app.app.test_client()
        # Clear all data before every test
        flask_app.opportunities.clear()
        flask_app.opportunity_id_counter = 1
        flask_app.application_id_counter = 1

    def test_create_opportunity_returns_201(self):
        payload = {
            'title': 'QA Engineer',
            'company': 'TestCorp',
            'location': 'London',
            'description': 'Test everything'
        }
        response = self.client.post(
            '/opportunities',
            data=json.dumps(payload),
            content_type='application/json'
        )
        self.assertEqual(response.status_code, 201)

    def test_get_opportunity_returns_correct_title(self):
        self.client.post('/opportunities',
            data=json.dumps({'title': 'Dev', 'company': 'Co',
                'location': 'NY', 'description': 'Code'}),
            content_type='application/json')
        response = self.client.get('/opportunities/1')
        self.assertEqual(response.get_json()['title'], 'Dev')

    def test_full_apply_flow(self):
        # Step 1: Create opportunity
        self.client.post('/opportunities',
            data=json.dumps({'title': 'Dev', 'company': 'Co',
                'location': 'NY', 'description': 'Code'}),
            content_type='application/json')
        # Step 2: Apply
        apply_response = self.client.post('/opportunities/1/apply',
            data=json.dumps({'applicant_name': 'Carol', 'email': 'c@x.com'}),
            content_type='application/json')
        self.assertEqual(apply_response.status_code, 201)
        # Step 3: Check applications
        apps = self.client.get('/opportunities/1/applications')
        self.assertEqual(len(apps.get_json()), 1)

    def test_delete_then_get_returns_404(self):
        self.client.post('/opportunities',
            data=json.dumps({'title': 'PM', 'company': 'Co',
                'location': 'Paris', 'description': 'Plan'}),
            content_type='application/json')
        self.client.delete('/opportunities/1')
        response = self.client.get('/opportunities/1')
        self.assertEqual(response.status_code, 404)

if __name__ == '__main__':
    unittest.main()
