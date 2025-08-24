from flask import Flask, render_template, request, redirect, url_for
import os, csv
from datetime import datetime

app = Flask(__name__, static_folder="static", template_folder="templates", instance_relative_config=True)
app.secret_key = os.environ.get("SECRET_KEY", "dev-secret-key")
os.makedirs(app.instance_path, exist_ok=True)

def save_submission(filename, fields):
    csv_path = os.path.join(app.instance_path, filename)
    exists = os.path.exists(csv_path)
    with open(csv_path, "a", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        if not exists:
            w.writerow(["ts"] + list(fields.keys()))
        w.writerow([datetime.utcnow().isoformat()] + list(fields.values()))

# Basic page routes (English)
@app.route("/")
@app.route("/index.html")
def index():
    return render_template("index.html")

@app.route("/about.html")
def about():
    return render_template("about.html")

@app.route("/services.html")
def services():
    return render_template("services.html")

@app.route("/contact.html", methods=["GET"])
def contact():
    return render_template("contact.html")

@app.route("/privacy.html")
def privacy():
    return render_template("privacy.html")

# Thank you endpoint receives POST from contact form and then shows thank_you page
@app.route("/thank-you", methods=["GET", "POST"])
def thank_you():
    if request.method == "POST":
        fields = {
            "name": request.form.get("name","").strip(),
            "email": request.form.get("email","").strip(),
            "phone": request.form.get("phone","").strip(),
            "service": request.form.get("service","").strip(),
            "message": request.form.get("message","").strip(),
        }
        save_submission("submissions_en.csv", fields)
        # Fall through to render the thank you page
    return render_template("thank_you.html")

# Spanish page routes
@app.route("/es/")
@app.route("/es/index.html")
def es_index():
    return render_template("es/index.html")

@app.route("/es/acerca.html")
def es_about():
    return render_template("es/acerca.html")

@app.route("/es/servicios.html")
def es_services():
    return render_template("es/servicios.html")

@app.route("/es/contacto.html", methods=["GET"])
def es_contact():
    return render_template("es/contacto.html")

@app.route("/es/privacidad.html")
def es_privacidad():
    return render_template("es/privacidad.html")

@app.route("/es/gracias", methods=["GET", "POST"])
def es_gracias():
    if request.method == "POST":
        fields = {
            "name": request.form.get("name","").strip(),
            "email": request.form.get("email","").strip(),
            "phone": request.form.get("phone","").strip(),
            "service": request.form.get("service","").strip(),
            "message": request.form.get("message","").strip(),
        }
        save_submission("submissions_es.csv", fields)
    return render_template("es/gracias.html")

if __name__ == "__main__":
    app.run(debug=True)
