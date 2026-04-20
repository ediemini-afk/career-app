# Career Opportunity Management Web Application

A Python web application for posting and applying for career opportunities.
Built with Flask. Tested with unit, integration, system, and REST API tests.

## How to Run

1. Install dependencies:
   pip install flask

2. Start the app:
   python app.py

3. Open your browser at:
   http://127.0.0.1:5000

## How to Run Tests

   python -m unittest discover -s tests -p "test_*.py" -v

## Project Structure

career_app/
|-- models/
|   |-- application.py
|   `-- opportunity.py
|-- tests/
|   |-- unit/
|   |-- integration/
|   |-- system/
|   `-- api/
|-- templates/
|   `-- index.html
`-- app.py

## Technologies Used

- Python 3
- Flask
- unittest (built-in Python testing framework)
- unittest.mock for mocking