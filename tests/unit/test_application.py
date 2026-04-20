import unittest
from models.application import Application

class TestApplication(unittest.TestCase):

    def setUp(self):
        # This runs before every test. It creates a fresh Application.
        self.appl = Application(
            id=1,
            applicant_name='Alice Smith',
            email='alice@email.com',
            opportunity_id=1
        )

    def test_applicant_name_is_stored(self):
        self.assertEqual(self.appl.applicant_name, 'Alice Smith')

    def test_email_is_stored(self):
        self.assertEqual(self.appl.email, 'alice@email.com')

    def test_opportunity_id_is_stored(self):
        self.assertEqual(self.appl.opportunity_id, 1)

    def test_json_returns_all_fields(self):
        result = self.appl.json()
        self.assertEqual(result['applicant_name'], 'Alice Smith')
        self.assertEqual(result['email'], 'alice@email.com')
        self.assertEqual(result['opportunity_id'], 1)

if __name__ == '__main__':
    unittest.main()

