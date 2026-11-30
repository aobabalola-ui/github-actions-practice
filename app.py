
from flask import Flask, jsonify

app = Flask(__name__)


def get_balance():
    return 1500


@app.route("/")
def home():
    return jsonify({
        "message": "Welcome to FinServe Banking API"
    })


@app.route("/balance")
def balance():
    return jsonify({
        "balance": get_balance()
    })


@app.route("/health")
def health():
    return jsonify({
        "status": "healthy"
    })


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
