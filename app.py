import os
from flask import Flask, render_template_string

app = Flask(__name__)
app.secret_key = os.environ.get("SECRET_KEY", "nutriba-holding-2026")

DASHBOARD_HTML = open(os.path.join(os.path.dirname(__file__), "dashboard.html")).read()

@app.route("/")
def index():
    return render_template_string(DASHBOARD_HTML)

@app.route("/logout")
def logout():
    return render_template_string(DASHBOARD_HTML)

@app.route("/health")
def health():
    return "Nutriba Holding Dashboard OK", 200

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)
