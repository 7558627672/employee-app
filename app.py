
from flask import Flask, jsonify

app = Flask(__name__)

employees = [
    {
        "id": 1,
        "name": "Aniket",
        "department": "Linux Administrator"
    },
    {
        "id": 2,
        "name": "Rahul",
        "department": "DevOps Engineer"
    }
]


@app.route("/", methods=["GET"])
def home():
    return jsonify({
        "message": "Employee Management Application",
        "version": "v1"
    })


@app.route("/health", methods=["GET"])
def health():
    return jsonify({
        "status": "healthy"
    }), 200


@app.route("/employees", methods=["GET"])
def get_employees():
    return jsonify(employees), 200


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)

