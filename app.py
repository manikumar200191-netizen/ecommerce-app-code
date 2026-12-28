from flask import Flask, jsonify

app = Flask(__name__)

PRODUCTS = [
    {"id": 1, "name": "Wireless Headphones", "price": 79.99},
    {"id": 2, "name": "Mechanical Keyboard", "price": 129.99},
    {"id": 3, "name": "USB-C Hub", "price": 39.99},
]

@app.route("/health")
def health():
    return jsonify({"status": "ok"}), 200

@app.route("/products")
def products():
    return jsonify(PRODUCTS), 200

@app.route("/")
def home():
    return jsonify({"service": "ecommerce-app", "message": "API is running"}), 200

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
