from flask import Flask, render_template, request, jsonify
from parser import extract_fields
from rules import route_claim

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/process", methods=["POST"])
def process():
    text = request.json["text"]

    data = extract_fields(text)
    route, reason = route_claim(data)

    mandatory = ["policy_number","policyholder_name","incident_date","location"]
    missing = [m for m in mandatory if not data.get(m)]

    return jsonify({
        "extractedFields": data,
        "missingFields": missing,
        "recommendedRoute": route,
        "reasoning": reason
    })

if __name__ == "__main__":
    app.run(debug=True)