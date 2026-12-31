"""
API Security - Laboratorio de Broken Access Control (vulnerable)
Solo para laboratorios aislados.
"""
from flask import Flask, jsonify, request
import secrets

app = Flask(__name__)

# Datos de ejemplo
USERS = {
    "1": {"username": "admin", "role": "admin", "email": "admin@test.local"},
    "2": {"username": "user1", "role": "user", "email": "user1@test.local"},
    "3": {"username": "user2", "role": "user", "email": "user2@test.local"},
}

@app.route("/api/users/<user_id>")
def get_user(user_id):
    """VULNERABLE: No verifica si el usuario autenticado tiene permisos para ver otro usuario."""
    if user_id in USERS:
        return jsonify(USERS[user_id])
    return jsonify({"error": "Not found"}), 404

@app.route("/api/users/<user_id>/role")
def change_role(user_id):
    """VULNERABLE: Cualquiera puede cambiar el rol."""
    if user_id in USERS:
        new_role = request.args.get("role", "user")
        if new_role in ("user", "admin"):
            USERS[user_id]["role"] = new_role
            return jsonify({"success": True, "role": new_role})
    return jsonify({"error": "Invalid"}), 400

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
