from flask import Flask, request, jsonify

app = Flask(__name__)

companies = []
employees = []

@app.route("/companies", methods=["GET"])
def get_companies():
    return jsonify(companies)

@app.route("/companies", methods=["POST"])
def create_company():
    data = request.get_json()
    companies.append(data)
    return jsonify({"message": "Company created"}), 201

@app.route("/employees", methods=["GET"])
def get_employees():
    return jsonify(employees)

@app.route("/employees", methods=["POST"])
def add_employee():
    data = request.get_json()
    employees.append(data)
    return jsonify({"message": "Employee added"}), 201

@app.route("/companies/<name>", methods=["GET"])
def company_details(name):
    for c in companies:
        if c["name"] == name:
            return jsonify(c)
    return jsonify({"error": "Not found"})

@app.route("/companies/<name>", methods=["DELETE"])
def delete_company(name):
    for c in companies:
        if c["name"] == name:
            companies.remove(c)
            return jsonify({"message": "Deleted"})
    return jsonify({"error": "Not found"})


if __name__ == "__main__":
    app.run(debug=True)
