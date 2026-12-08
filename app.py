from flask import Flask

app = Flask(__name__)

@app.route("/home")
def hello_world():
    return "<p>Hello, World! This is a simple Flask app.</p>"


@app.route("/predict")
def hello_world():
    return "<p>Hello, World! This is a simple Flask app.</p>"


if __name__ == "__main__":
    app.run(debug=True)