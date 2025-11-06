from flask import Flask, request, jsonify, render_template
from summarizer import generate_summary

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/summarize", methods=["POST"])
def summarize():
    data = request.json
    text = data.get("text", "")
    summary = generate_summary(text)
    return jsonify({"summary": summary})
if __name__ == "__main__":
    app.run(debug=True, use_reloader=True)
