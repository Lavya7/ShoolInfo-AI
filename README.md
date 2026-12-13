# ShoolInfo-AI
A modular, web-based university information assistant built with Python, Flask, HTML, CSS, and JavaScript. Features three dedicated rule-based chatbots for exploring campus facilities, academic courses, and faculty profiles.

## Key Features
**Campus Information Chatbot:** Provides details on academic blocks, libraries, sports grounds, gardens, cafeterias, hostels, and other campus facilities.
**Courses Information Chatbot:** Helps users explore academic programmes including course names, departments, duration, eligibility, and descriptions.
**Faculty Information Chatbot:** Displays department-wise faculty profiles, designations, qualifications, and specializations (with on-demand contact details).

## Tech Stack
**Backend:** Python, Flask
**Frontend:** HTML5, CSS3, JavaScript
**Logic:** Modular Rule-Based Keyword Matching

## Project Structure
```text
ShoolInfo-AI/
├── app.py                  # Main Flask application
├── bots/                   # Rule-based chatbot modules
│   ├── campus_bot.py
│   ├── courses_bot.py
│   └── faculty_bot.py
├── data/                   # Predefined datasets
│   ├── campus_data.py
│   ├── courses_data.py
│   └── faculty_data.py
├── templates/
│   └── index.html          # Main UI template
└── static/
    ├── css/style.css       # Styling
    └── js/app.js           # Frontend interactivity
