
from flask import Flask, jsonify

app = Flask(__name__)

@app.route("/api/health", methods=["GET"])
def health():
    return jsonify({
        "status": "OK",
        "message": "API ENSAH fonctionne correctement",
        "version": "1.0"
    }), 200

@app.route("/")
def home():
    return jsonify({
        "message": "Version 2 - TP8 Kubernetes"
    })

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
