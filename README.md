# Python App CI/CD Pipeline

Flask app that is automatically deployed to AWS EC2 on every GitHub push.

**Flow:** GitHub → Webhook → Jenkins → SSH → Target EC2 (Gunicorn)

## Tech Stack
Python, Flask, Gunicorn, Jenkins, GitHub Webhooks, AWS EC2

## Run Locally
    python3 -m venv venv
    source venv/bin/activate
    pip install -r requirements.txt
    python3 app.py

Open http://localhost:5000