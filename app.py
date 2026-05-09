from flask import Flask, render_template
import subprocess

app = Flask(__name__)

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/start_exam')
def start_exam():

    subprocess.Popen(["python", "detector.py"])

    return "Exam Started Successfully"

app.run(debug=True)