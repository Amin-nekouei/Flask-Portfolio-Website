from datetime import datetime

from flask import Flask, render_template, send_from_directory

app = Flask(__name__, static_folder="static")


@app.context_processor
def inject_year():
    """Make the current year available to every template (used in the footer)."""
    return {"year": datetime.now().year}


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/projects/")
def projects():
    return render_template("projects.html")


@app.route("/contact")
def contact():
    return render_template("contact.html")


@app.route("/resume")
def resume():
    return render_template("resume.html")


@app.route("/static/<path:path>")
def send_static(path):
    return send_from_directory("static", path)


if __name__ == "__main__":
    app.run(debug=True)
