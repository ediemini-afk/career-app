from flask import Flask, request, jsonify
from models.opportunity import Opportunity
from models.application import Application

app = Flask(__name__)
from flask import render_template
# In-memory storage (like the professor's example)
opportunities = {}
opportunity_id_counter = 1
application_id_counter = 1


# ENDPOINT 1: Get all opportunities
@app.route('/opportunities', methods=['GET'])
def get_opportunities():
    return jsonify([o.json() for o in opportunities.values()])


# ENDPOINT 2: Create a new opportunity
@app.route('/opportunities', methods=['POST'])
def create_opportunity():
    global opportunity_id_counter
    data = request.get_json()
    opp = Opportunity(
        id=opportunity_id_counter,
        title=data['title'],
        company=data['company'],
        location=data['location'],
        description=data['description']
    )
    opportunities[opportunity_id_counter] = opp
    opportunity_id_counter += 1
    return jsonify(opp.json()), 201


# ENDPOINT 3: Get one opportunity by ID
@app.route('/opportunities/<int:id>', methods=['GET'])
def get_opportunity(id):
    opp = opportunities.get(id)
    if not opp:
        return jsonify({'error': 'Not found'}), 404
    return jsonify(opp.json())


# ENDPOINT 4: Delete an opportunity
@app.route('/opportunities/<int:id>', methods=['DELETE'])
def delete_opportunity(id):
    if id not in opportunities:
        return jsonify({'error': 'Not found'}), 404
    del opportunities[id]
    return jsonify({'message': 'Deleted successfully'})


# ENDPOINT 5: Apply to an opportunity
@app.route('/opportunities/<int:id>/apply', methods=['POST'])
def apply_to_opportunity(id):
    global application_id_counter
    opp = opportunities.get(id)
    if not opp:
        return jsonify({'error': 'Not found'}), 404
    data = request.get_json()
    appl = Application(
        id=application_id_counter,
        applicant_name=data['applicant_name'],
        email=data['email'],
        opportunity_id=id
    )
    opp.add_application(appl)
    application_id_counter += 1
    return jsonify(appl.json()), 201

@app.route('/')
def index():
    return render_template('index.html')

# ENDPOINT 6: Get all applications for an opportunity
@app.route('/opportunities/<int:id>/applications', methods=['GET'])
def get_applications(id):
    opp = opportunities.get(id)
    if not opp:
        return jsonify({'error': 'Not found'}), 404
    return jsonify([a.json() for a in opp.applications])


if __name__ == '__main__':
    app.run(debug=True)


'''@app.route(...) is a decorator. It tells Flask: when someone visits this URL with this method, run this function.
request.get_json() reads the JSON body that was sent with the request.
jsonify() converts a Python dictionary into a proper JSON response.
The 201 after jsonify() sets the HTTP status code (201 = Created).
404 means Not Found. We return this when an ID does not exist.
global opportunity_id_counter lets us modify the counter from inside the function.
'''