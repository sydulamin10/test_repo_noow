from flask import Flask

app = Flask(__name__)

@app.route("/success/<int:score>")
def success(score):
    return f"You pass the test! and the result is: {score}"

@app.route("/failure/<int:score>")
def failure(score):
    return f"You fail the test! and the result is: {score}"


@app.route("/myres/<int:score>")
def myres(score):
    result = ""
    if score >= 50:
        result = success(score)
    else:
        result = failure(score)
    return result


if __name__ == "__main__":
    app.run(debug=True)