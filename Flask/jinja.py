from flask import Flask, render_template, request, redirect , url_for

app = Flask(__name__)


@app.route("/")
def greet():
    return "welcome to my app. This is starting"


@app.route("/index", methods=['GET'])
def index():
  return render_template("index.html")

@app.route("/about")
def about():
  return render_template("about.html")

@app.route('/submit', methods=['GET' , 'POST'])
def submit():
    if request.method == 'POST':
        name = request.form['name']
        return f"Hello {name}"
    return render_template('form.html')

@app.route('/success/<int:score>')
def success(score):
    results = ""
    if score > 50:
        results = "You passed"
    else:
        results = "You failed"

    return render_template('result.html', results=results)

@app.route('/successres/<int:score>')
def success_res(score):
    results = ""
    if score > 50:
        results = "You passed"
    else:
        results = "You failed"
    exp = {'score': score, 'results': results, 'message': 'This is a message'}
    return render_template('result1.html', results=exp)

@app.route('/ifsuccess/<int:score>')
def if_success(score):
    return render_template('result2.html', results=score)

@app.route('/getResult', methods=['GET', 'POST'])
def get_result():
    if request.method == 'POST':
        science = int(request.form['science'])
        maths = int(request.form['maths'])
        c = int(request.form['c'])
        datascience = int(request.form['datascience'])
        total = science + maths + c + datascience
        average = total / 4
        return redirect(url_for('ifsuccess', score=average))
    return render_template('getResult.html')

if __name__ == "__main__":
    app.run(debug=True, port=8000)
