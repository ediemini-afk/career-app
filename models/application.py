class Application:
    def __init__(self, id, applicant_name, email, opportunity_id):
        self.id = id
        self.applicant_name = applicant_name
        self.email = email
        self.opportunity_id = opportunity_id

    def json(self):
        return {
            'id': self.id,
            'applicant_name': self.applicant_name,
            'email': self.email,
            'opportunity_id': self.opportunity_id
        }

'''__init__: This runs when you create a new Application object. It saves the data.
json(): This converts the object into a plain Python dictionary, which Flask can send as a JSON response.
'''