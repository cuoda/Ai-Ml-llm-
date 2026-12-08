from flask import Flask

app = Flask(__name__)


@app.route("/")
def greet():
    return "welcome to my app. This is starting"

@app.route("/bye")
def bye():
    return "goodbye"


if __name__ == "__main__":
    app.run(debug=True, port=8000)
