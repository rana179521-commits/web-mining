from flask import Flask, render_template, request
import pandas as pd

app = Flask(__name__)

# تحميل البيانات من ملف CSV
df = pd.read_csv("data/raw/students_full.csv")

@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        query = request.form["query"]
        results = df[df["name"].str.contains(query, case=False, na=False)].to_dict(orient="records")
        return render_template("results.html", query=query, results=results)
    return render_template("index.html")

@app.route("/stats")
def stats():
    accepted_count = len(df[df["status"] == "مقبول"])
    rejected_count = len(df[df["status"] != "مقبول"])
    return render_template("stats.html", accepted_count=accepted_count, rejected_count=rejected_count)

if __name__ == "__main__":
    app.run(debug=True, host="127.0.0.1", port=5000)
