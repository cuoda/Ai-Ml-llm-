from flask import Flask , jsonify , request

app = Flask(__name__)

#initial data for my todo list
items = [
    {"id": 1, "name": "Learn Flask", "description":"learn how to use flask"},
    {"id": 2, "name": "Learn Python", "description":"learn how to use python"},
]

@app.route('/')
def home():
    return "Welcome to the sample Flask-app"

@app.route('/items', methods=['GET'])
def get_items():
    return jsonify(items)

@app.route('/items/<int:item_id>', methods=['GET'])
def get_item(item_id):
    item = next((item for item in items if item["id"] == item_id), None)
    if item:
        return jsonify(item)
    return jsonify({"error": "Item not found"}), 404

@app.route('/items', methods=['POST'])
def create_item():
    item = request.get_json()
    items.append(item)
    return jsonify(item), 201

if __name__ == "__main__":
    app.run(debug=True, port=8000)