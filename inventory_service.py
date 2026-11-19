"""Inventory Management API for Docker container."""
from flask import Flask, jsonify, request
from inventory import OrganizationInventory

app = Flask(__name__)
storage = OrganizationInventory("Main Warehouse")

storage.add_resource("RES-101", "Office Monitor 27\"", "IT", 4, 300.0)
storage.add_resource("RES-102", "Printer Paper A4", "Stationery", 2, 5.0)
storage.add_resource("RES-103", "Ergonomic Desk", "Furniture", 15, 250.0)

@app.route("/", methods=["GET"])
def home():
    return jsonify({
        "status": "online",
        "service": "Inventory Service",
        "endpoints": ["/api/resources", "/api/resources/<id>"]
    }), 200

@app.route("/api/resources", methods=["GET"])
def get_resources():
    data = [
        {
            "id": res.resource_id,
            "name": res.name,
            "category": res.category,
            "quantity": res.quantity,
            "unit_price": res.unit_price,
            "total_value": res.total_price(),
        }
        for res in storage.resources.values()
    ]
    return jsonify({"organization": storage.organization_name, "resources": data}), 200

@app.route("/api/resources/<res_id>", methods=["GET"])
def get_resource(res_id):
    if res_id not in storage.resources:
        return jsonify({"error": "Resource not found"}), 404
    res = storage.resources[res_id]
    return jsonify({
        "id": res.resource_id,
        "name": res.name,
        "quantity": res.quantity,
        "unit_price": res.unit_price,
    }), 200

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5001, debug=True)
