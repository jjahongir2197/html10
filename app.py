from flask import Flask, render_template, request

app = Flask(__name__)

@app.route("/", methods=["GET","POST"])
def dashboard():

    if request.method == "POST":

        username = request.form["username"]

        return f"Xush kelibsiz {username}! Dashboard ochildi."

    return render_template("index.html")

app.run(debug=True)
