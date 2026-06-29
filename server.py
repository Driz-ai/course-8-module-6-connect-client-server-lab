from flask import Flask, jsonify, request
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

events = [
    {"id": 1, "title": "Team Meeting"},
    {"id": 2, "title": "Project Demo"}
]


@app.route('/')
def home():
    return jsonify({"message" : "welcome"})




@app.route('/events', methods=["GET"])
def get_event():
    return jsonify(events)



@app.route('/events', methods=['POST'])
def create_event():
    data = request.get_json()

    if not data or "title" not in data:
    # if "title" not in data:
        return jsonify({"message" : "title is required"}),400
    new_id = max(event["id"] for event in events) + 1 if events else 1
    new_data = {
        "id" : new_id,
        "title" : data["title"]
    }
    events.append(new_data)
    return jsonify(new_data),201



# Create a list called 'events' with a couple of sample event dictionaries
# Each dictionary should have an 'id' and a 'title'

# TASK: Create a route for "/"
# This route should return a JSON welcome message

# TASK: Create a GET route for "/events"
# This route should return the full list of events as JSON

# TASK: Create a POST route for "/events"
# This route should:
# 1. Get the JSON data from the request
# 2. Validate that "title" is provided
# 3. Create a new event with a unique ID and the provided title
# 4. Add the new event to the events list
# 5. Return the new event with status code 201

if __name__ == "__main__":
    app.run(port = 5000,debug=True)
