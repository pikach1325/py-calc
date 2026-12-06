from flask import Flask, jsonify

app = Flask(__name__)


@app.route("/")
def home():
    return jsonify({
        "message": "Flask Calculator API",
        "endpoints": {
            "add": {
                "path": "/add/<int:a>/<int:b>",
                "example": "/add/5/3",
            },
            "subtract": {
                "path": "/subtract/<int:a>/<int:b>",
                "example": "/subtract/10/4",
            },
        },
    })


@app.route("/add/<int:a>/<int:b>")
def add(a, b):
    return jsonify({"result": a + b})


@app.route("/subtract/<int:a>/<int:b>")
def subtract(a, b):
    return jsonify({"result": a - b})


if __name__ == "__main__":
    app.run(debug=True)
