from flask import Flask, render_template, request
from rk4 import rk4

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")


@app.route("/solve", methods=["POST"])
def solve():

    equation = request.form["equation"]

    x0 = float(request.form["x0"])

    y0 = float(request.form["y0"])

    h = float(request.form["h"])

    xn = float(request.form["xn"])

    try:

        result = rk4(
            equation,
            x0,
            y0,
            h,
            xn
        )

        return render_template(
            "result.html",
            result=result
        )

    except Exception as e:

        return render_template(
            "index.html",
            error=str(e)
        )

    


if __name__ == "__main__":
    app.run(debug=True)