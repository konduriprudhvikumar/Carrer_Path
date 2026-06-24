from flask import Flask, render_template, request

app = Flask(__name__)

career_db = {

    "python": "Software Developer",

    "machine learning": "Data Scientist",

    "deep learning": "AI Engineer",

    "html": "Frontend Developer",

    "css": "Frontend Developer",

    "javascript": "Frontend Developer",

    "react": "Frontend Developer",

    "sql": "Database Administrator",

    "cybersecurity": "Security Analyst",

    "cloud": "Cloud Engineer",

    "aws": "Cloud Engineer",

    "networking": "Network Engineer"

}

career_info = {

    "Software Developer":
    {
        "skills":
        ["Python", "DSA", "Git"],

        "roadmap":
        "Learn Python → DSA → Projects → Interviews"
    },

    "Data Scientist":
    {
        "skills":
        ["Python", "Pandas", "Machine Learning"],

        "roadmap":
        "Learn Python → Statistics → ML → Projects"
    },

    "AI Engineer":
    {
        "skills":
        ["Python", "Deep Learning", "TensorFlow"],

        "roadmap":
        "Learn ML → DL → AI Projects"
    },

    "Frontend Developer":
    {
        "skills":
        ["HTML", "CSS", "JavaScript", "React"],

        "roadmap":
        "HTML → CSS → JS → React"
    },

    "Security Analyst":
    {
        "skills":
        ["Networking", "Linux", "Security"],

        "roadmap":
        "Networking → Linux → Ethical Hacking"
    },

    "Cloud Engineer":
    {
        "skills":
        ["AWS", "Docker", "Kubernetes"],

        "roadmap":
        "Cloud Basics → AWS → DevOps"
    }
}


@app.route("/", methods=["GET", "POST"])
def home():

    result = None

    if request.method == "POST":

        skills = request.form["skills"].lower()

        recommended = []

        for skill, career in career_db.items():

            if skill in skills:

                if career not in recommended:
                    recommended.append(career)

        result = []

        for career in recommended:

            result.append({

                "career": career,

                "skills":
                career_info[career]["skills"],

                "roadmap":
                career_info[career]["roadmap"]

            })

    return render_template(
        "index.html",
        result=result
    )


if __name__ == "__main__":
    app.run(debug=True)