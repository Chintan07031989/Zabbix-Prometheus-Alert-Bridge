from flask import Blueprint, jsonify, request

api = Blueprint("api", __name__)

@api.get("/health")
def health():
    return jsonify({"status": "healthy"}), 200

@api.post("/webhook/alertmanager")
def alertmanager_webhook():
    payload = request.get_json(silent=True)

    if payload is None:
        return jsonify({
            "status": "error",
            "message": "Request body must contain valid JSON"
        }), 400

    alerts = payload.get("alerts", [])
    if not isinstance(alerts, list):
        return jsonify({
            "status": "error",
            "message": "The 'alerts' field must be an array"
        }), 400

    return jsonify({
        "status": "accepted",
        "received": len(alerts)
    }), 202
