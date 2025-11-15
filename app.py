from flask import Flask, request, render_template
from parser import extract_text, extract_details
from models import Candidate, session

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def upload():
    if request.method == "POST":
        file = request.files["resume"]
        filename = "uploads/" + file.filename
        file.save(filename)

        text = extract_text(filename)
        data = extract_details(text)

        candidate = Candidate(
            name=data["name"],
            email=data["email"],
            phone=data["phone"],
            skills=data["skills"]
        )
        session.add(candidate)
        session.commit()

        return "Resume Parsed & Saved Successfully!"

    return render_template("upload.html")

if __name__ == "__main__":
    app.run(debug=True)
