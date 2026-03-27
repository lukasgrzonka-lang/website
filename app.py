from flask import Flask, render_template, request

app = Flask(__name__)

# Origami-Daten (Faktor + Anleitung)
origami_data = {
    "kranich": {
        "name": "Kranich",
        "factor": 0.4,
        "instructions": "1. Quadrat falten\n2. Diagonalen falten\n3. Flügel formen..."
    },
    "frosch": {
        "name": "Frosch",
        "factor": 0.3,
        "instructions": "1. Rechteck falten\n2. Beine formen..."
    }
}

@app.route("/")
def index():
    return render_template("index.html", origamis=origami_data)

@app.route("/origami/<name>", methods=["GET", "POST"])
def origami(name):
    data = origami_data[name]
    result = None

    if request.method == "POST":
        mode = request.form.get("mode")
        value = float(request.form.get("value"))

        if mode == "paper_to_model":
            result = value * data["factor"]
        elif mode == "model_to_paper":
            result = value / data["factor"]

    return render_template("origami.html", data=data, result=result)

if __name__ == "__main__":
    app.run(debug=True)