# AI Online Exam Guardian System

## Project Overview
The AI Online Exam Guardian System is an AI-based online exam monitoring project developed using Python, Flask, OpenCV, HTML, CSS, and JavaScript.

This system helps monitor students during online examinations using webcam monitoring and browser activity tracking.

---

## Features
- Face Detection
- Multiple Face Detection Warning
- No Face Detection Warning
- Trust Score Monitoring
- Browser Tab Switching Detection
- Report Generation

---

## Technologies Used
- Python
- Flask
- OpenCV
- HTML
- JavaScript

---

## Project Structure

AI_Exam_Guardian/

│── app.py  
│── detector.py  
│── report.txt  
│── requirements.txt  
│── README.md  
│── haarcascade_frontalface_default.xml  

templates/  
│── index.html  

---

## Installation Steps

### 1. Install Python

Download Python from:
https://www.python.org/downloads/

---

### 2. Install Required Libraries

Run:

pip install -r requirements.txt

---

### 3. Run Project

Run Flask server:

python app.py

Open browser:

http://127.0.0.1:5000

---

## Project Workflow

1. User opens exam website
2. User clicks Start Exam
3. Webcam monitoring starts
4. Face detection begins
5. Tab switching monitored
6. Trust score updated
7. Report generated

---

## Future Enhancements
- Eye Tracking
- Audio Monitoring
- Database Integration
- Student Login System
- AI Behavior Analysis

---

## Developed For
Internship Mini Project