from flask import Flask, render_template, request
import PyPDF2

app = Flask(__name__)

# Skills list
skills = [
    "python",
    "java",
    "sql",
    "machine learning",
    "html",
    "css",
    "javascript",
    "data science",
    "c++",
    "flask",
    "django",
    "power bi",
    "excel",
    "git"
]

# Extract text from uploaded PDF
def extract_text(pdf_file):
    text = ""

    try:
        reader = PyPDF2.PdfReader(pdf_file)

        for page in reader.pages:
            page_text = page.extract_text()
            if page_text:
                text += page_text

    except:
        text = ""

    return text.lower()


# Home Page
@app.route("/")
def home():
    return render_template("index.html")


# Analyze Resume
@app.route("/analyze", methods=["POST"])
def analyze():
    file = request.files["resume"]

    if not file:
        return render_template("index.html")

    resume_text = extract_text(file)

    found_skills = []
    missing_skills = []

    for skill in skills:
        if skill in resume_text:
            found_skills.append(skill)
        else:
            missing_skills.append(skill)

    # Score Calculation
    score = len(found_skills) * 8
    if score > 100:
        score = 100

    # Interview Questions
    questions = []

    if "python" in found_skills:
        questions.append("Explain Python OOP concepts.")

    if "sql" in found_skills:
        questions.append("What is JOIN in SQL?")

    if "machine learning" in found_skills:
        questions.append("What is supervised learning?")

    if "html" in found_skills:
        questions.append("Difference between HTML and HTML5?")

    if "javascript" in found_skills:
        questions.append("What is DOM in JavaScript?")

    if len(questions) == 0:
        questions.append("Please add more technical skills in your resume.")

    return render_template(
        "index.html",
        score=score,
        found_skills=", ".join(found_skills),
        missing_skills=", ".join(missing_skills),
        questions=questions
    )


# Required for local run
if __name__ == "__main__":
    app.run(debug=True)