import unittest
from models.opportunity import Opportunity
from models.application import Application

class TestOpportunity(unittest.TestCase):

    def setUp(self):
        self.opp = Opportunity(
            id=1,
            title='Python Developer',
            company='TechCorp',
            location='Remote',
            description='Build cool things'
        )

    def test_title_is_stored(self):
        self.assertEqual(self.opp.title, 'Python Developer')

    def test_company_is_stored(self):
        self.assertEqual(self.opp.company, 'TechCorp')

    def test_starts_with_no_applications(self):
        self.assertEqual(len(self.opp.applications), 0)

    def test_json_contains_all_keys(self):
        result = self.opp.json()
        self.assertIn('title', result)
        self.assertIn('company', result)
        self.assertIn('applications', result)

    def test_json_applications_is_empty_list(self):
        result = self.opp.json()
        self.assertEqual(result['applications'], [])

    def test_repr_contains_company_name(self):
        self.assertIn('TechCorp', repr(self.opp))

if __name__ == '__main__':
    unittest.main()
