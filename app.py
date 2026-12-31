from dotenv import load_dotenv; load_dotenv() 
from flask import Flask, render_template, jsonify 

app = Flask(__name__)

JOBS = [
  {
    "id": 1,
    "title": "Backend Developer",
    "location": "Remote, Netherlands",
    "salary": "$70,000", 
  },

   {
      "id": 2,
      "title": "Django Developer",
      "location": "Poland",
      "salary": "$42,000", 
    },

     {
        "id": 3,
        "title": "API Developer, Python",
        "location": "Remote",
      },

       {
          "id": 4,
          "title": "Backend Engineer",
          "location": "San Francisco",
          "salary": "$ 10,000, 000", 
        }
]

@app.route("/")
def hello_world():
  return render_template("home.html", jobs=JOBS)

@app.route("/api/jobs")
def list_jobs():
  return jsonify(JOBS)

if __name__ == "__main__":
  app.run(host = "0.0.0.0", debug=True)
  