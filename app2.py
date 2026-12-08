from flask import Flask, render_template, request
import pickle
import sklearn as sns

app = Flask(__name__)
model = pickle.load(open("model/linear_model.pkl", "rb"))

@app.route("/home", methods=["GET", "POST"])
def home():
    score = float(request.form.get("score", 0))
    print(score)
    prediction = model.predict([[score]])
    return render_template("home.html", score=score, prediction=prediction)

if __name__ == "__main__":
    app.run(debug=True)