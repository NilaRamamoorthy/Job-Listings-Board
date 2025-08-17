from flask import Flask, render_template

app = Flask(__name__)

@app.route("/jobs")
def jobs():
    jobs = [
        {
            "title": "Software Engineer",
            "company": "Google",
            "logo": "google.png",
            "location": "Mountain View, CA",
            "remote": True
        },
        {
            "title": "Product Manager",
            "company": "Amazon",
            "logo": "amazon.png",
            "location": "Seattle, WA",
            "remote": False
        },
        {
            "title": "Frontend Developer",
            "company": "Meta",
            "logo": "meta.png",
            "location": "Remote",
            "remote": True
        }
    ]
    return render_template("jobs.html", jobs=jobs)

if __name__ == "__main__":
    app.run(debug=False)
