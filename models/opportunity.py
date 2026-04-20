from models.application import Application

class Opportunity:
    def __init__(self, id, title, company, location, description):
        self.id = id
        self.title = title
        self.company = company
        self.location = location
        self.description = description
        self.applications = []

    def add_application(self, application):
        self.applications.append(application)

    def json(self):
        return {
            'id': self.id,
            'title': self.title,
            'company': self.company,
            'location': self.location,
            'description': self.description,
            'applications': [a.json() for a in self.applications]
        }

    def __repr__(self):
        return f'Opportunity({self.title} at {self.company})'

'''self.applications = []: Every new opportunity starts with zero applications.
add_application(): Adds an Application object into the list. This links the two classes together.
json(): The [a.json() for a in self.applications] part calls json() on every application inside, creating a nested structure.
__repr__(): Makes the object print in a readable way, useful for debugging.
'''