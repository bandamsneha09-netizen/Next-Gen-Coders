from flask import Flask, render_template, request

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def home():
    recommendation = ""

    if request.method == "POST":
        gender = request.form["gender"]
        occasion = request.form["occasion"]

        if gender == "Female":
            if occasion == "College":
                recommendation = "Kurti with jeans, sneakers"
            elif occasion == "Party":
                recommendation = "Stylish dress, heels"
            elif occasion == "Office":
                recommendation = "Formal top, trousers"
            elif occasion == "Wedding":
                recommendation = "Saree or Lehenga"

        elif gender == "Male":
            if occasion == "College":
                recommendation = "T-shirt, jeans, sneakers"
            elif occasion == "Party":
                recommendation = "Shirt, pants, loafers"
            elif occasion == "Office":
                recommendation = "Formal shirt, trousers"
            elif occasion == "Wedding":
                recommendation = "Kurta pajama or sherwani"

    return render_template("index.html", result=recommendation)

if __name__ == "__main__":
    app.run(debug=True)
