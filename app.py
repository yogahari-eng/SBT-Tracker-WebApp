from flask import Flask, jsonify, render_template
import json

app = Flask(__name__)

STATUS_FILE = "stops.json"

# HOME PAGE
@app.route("/")
def home():
    return render_template("home.html")

# GOING PAGE
@app.route("/going")
def going():
    return render_template("index.html")

# RETURN PAGE
@app.route("/return")
def return_page():
    return render_template("return.html")

# STATUS API
@app.route("/status")
def status():
    try:
        with open(STATUS_FILE) as f:
            data = json.load(f)
        return jsonify(data)
    except:
        return jsonify({"current_stop": "Madurai"})

if __name__ == "__main__":
    app.run(debug=True)