📘 Smart Task Analyzer – Full Stack Project

A mini full-stack application built using Django (Backend) and HTML/CSS/JavaScript (Frontend) to help users prioritize tasks based on urgency, importance, effort, and dependencies.

The app takes a list of tasks in JSON format, analyzes them using a custom scoring algorithm, and displays priority scores visually.

🚀 Features
✔ Task Analyzer (Scoring Algorithm)

Scores tasks based on:

Urgency

Importance

Effort

Dependencies

Provides TOP 3 tasks with explanation

Color-coded priority cards

🧠 Algorithm Design
1. Urgency (Highest Weight)
Overdue: +100  
Due soon (1–3 days): +50–70  
This week: +30  
Else: +10  

2. Importance
score += importance * 8

3. Effort

≤2 hours: quick win → +15

≥8 hours: heavy task → −10

4. Dependencies

Has dependencies → −20

No dependencies → +10

🏗 Project Structure
task-analyzer/
├── backend/
├── tasks/
├── frontend/
│   ├── index.html
│   ├── styles.css
│   └── script.js
├── manage.py
└── README.md

⚙️ Running the Project (Local Setup)
1. Clone Repository
git clone <your repo URL>
cd task-analyzer

2. Create Virtual Environment
python -m venv venv


Activate:

Windows: venv\Scripts\activate

Mac/Linux: source venv/bin/activate

3. Install Packages
pip install django django-cors-headers

4. Run Migrations
python manage.py makemigrations
python manage.py migrate

5. Start Django Server
python manage.py runserver


Your backend is now running on:

http://127.0.0.1:8000/

6. Open Frontend

Open this file in your browser:

frontend/index.html

🌐 API Endpoints
Endpoint	Method	Description
/api/tasks/analyze/	POST	Returns all tasks with priority score
/api/tasks/suggest/	POST	Returns TOP 3 tasks + explanation
🧪 Test JSON Example
{
  "tasks": [
    {
      "title": "Finish Assignment",
      "due_date": "2025-12-01",
      "importance": 8,
      "estimated_hours": 3,
      "dependencies": []
    }
  ]
}

🚀 Deployment (PythonAnywhere)
1. Push entire project to GitHub
2. Login to PythonAnywhere
3. Open Bash console
4. Clone repo
5. Create venv
6. Install dependencies
7. Configure ALLOWED_HOSTS, CORS, static files
8. Setup web app
9. Reload app

Your live site will be:

https://<yourusername>.pythonanywhere.com