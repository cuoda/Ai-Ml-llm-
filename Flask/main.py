from flask import Flask, render_template

app = Flask(__name__)


@app.route("/")
def greet():
    return "welcome to my app. This is starting"


@app.route("/index")
def index():
  return render_template("index.html")

@app.route("/about")
def about():
  return render_template("about.html")


if __name__ == "__main__":
    app.run(debug=True, port=8000)
