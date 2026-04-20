import unittest
import json
from unittest.mock import patch
import app as flask_app

class TestOpportunityAPI(unittest.TestCase):

    def setUp(self):
        self.client = flask_app.app.test_client()
        flask_app.opportunities.clear()
        flask_app.opportunity_id_counter = 1
        flask_app.application_id_counter = 1

    # Test 1: Empty list on start
    def test_get_opportunities_returns_empty_list(self):
        response = self.client.get('/opportunities')
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.get_json(), [])

    # Test 2: Creating returns 201 and correct data
    def test_create_opportunity_returns_correct_data(self):
        response = self.client.post('/opportunities',
            data=json.dumps({
                'title': 'Backend Dev',
                'company': 'StartupX',
                'location': 'Remote',
                'description': 'Build APIs'
            }),
            content_type='application/json')
        self.assertEqual(response.status_code, 201)
        body = response.get_json()
        self.assertEqual(body['title'], 'Backend Dev')
        self.assertEqual(body['company'], 'StartupX')

    # Test 3: 404 for non-existent opportunity
    def test_get_nonexistent_opportunity_returns_404(self):
        response = self.client.get('/opportunities/999')
        self.assertEqual(response.status_code, 404)
        self.assertIn('error', response.get_json())

    # Test 4: Delete non-existent returns 404
    def test_delete_nonexistent_opportunity_returns_404(self):
        response = self.client.delete('/opportunities/999')
        self.assertEqual(response.status_code, 404)

    # Test 5: Apply to non-existent opportunity returns 404
    def test_apply_to_nonexistent_opportunity_returns_404(self):
        response = self.client.post('/opportunities/999/apply',
            data=json.dumps({'applicant_name': 'Dan', 'email': 'd@x.com'}),
            content_type='application/json')
        self.assertEqual(response.status_code, 404)

    # Test 6: MOCK EXAMPLE
    # We use patch() to replace the real opportunities dictionary
    # with a fake empty one. This isolates the test completely.
    @patch('app.opportunities', {})
    def test_get_with_mocked_empty_storage(self):
        response = self.client.get('/opportunities')
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.get_json(), [])

if __name__ == '__main__':
    unittest.main()
