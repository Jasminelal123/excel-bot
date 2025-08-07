from flask import Flask, request, jsonify, send_from_directory
import pandas as pd
import os

app = Flask(__name__, static_folder='static')

df = None

@app.route('/')
def index():
    return send_from_directory(app.static_folder, 'index.html')

# Add the rest of your routes below this
@app.route('/upload', methods=['POST'])
def upload_file():
    global df
    file = request.files["file"]
    df = pd.read_excel(file)
    return jsonify({"message": "File uploaded successfully."})

@app.route("/chat", methods=["POST"])
def chat():
    global df
    question = request.json.get("question", "").lower()

    if df is None:
        return jsonify({"answer": "Please upload a file first."})

    if "columns" in question:
        return jsonify({"answer": f"Columns: {', '.join(df.columns)}"})

    if "shape" in question or "size" in question:
        return jsonify({"answer": f"Shape: {df.shape}"})

    if "missing" in question:
        missing = df.isnull().sum().to_dict()
        return jsonify({"answer": f"Missing values: {missing}"})

    if "summary" in question:
        stats = df.describe().to_dict()
        return jsonify({"answer": f"Summary statistics: {stats}"})

    return jsonify({"answer": "I didn't understand your question. Try asking about columns, shape, or summary."})

if __name__ == "__main__":
    app.run(debug=True)

