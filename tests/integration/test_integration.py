import unittest
from models.opportunity import Opportunity
from models.application import Application

class TestOpportunityApplicationIntegration(unittest.TestCase):

    def setUp(self):
        self.opp = Opportunity(1, 'Data Analyst', 'DataCo', 'Berlin', 'Analyze data')
        self.appl = Application(1, 'Bob Jones', 'bob@email.com', 1)

    def test_application_can_be_added_to_opportunity(self):
        self.opp.add_application(self.appl)
        self.assertEqual(len(self.opp.applications), 1)

    def test_application_stored_with_correct_name(self):
        self.opp.add_application(self.appl)
        stored = self.opp.applications[0]
        self.assertEqual(stored.applicant_name, 'Bob Jones')

    def test_two_applications_can_be_added(self):
        appl2 = Application(2, 'Carol White', 'carol@email.com', 1)
        self.opp.add_application(self.appl)
        self.opp.add_application(appl2)
        self.assertEqual(len(self.opp.applications), 2)

    def test_json_contains_nested_application_data(self):
        self.opp.add_application(self.appl)
        result = self.opp.json()
        self.assertEqual(len(result['applications']), 1)
        self.assertEqual(result['applications'][0]['email'], 'bob@email.com')

if __name__ == '__main__':
    unittest.main()
