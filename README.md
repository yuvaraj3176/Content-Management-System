📘 Content Management System (CMS)

A web-based Content Management System developed using Python and Flask that allows users to create, view, update, and delete content through a simple and user-friendly interface.

This project demonstrates CRUD operations, Flask routing, database integration, and basic UI design, making it suitable for academic submission, viva, and beginner-level real-world applications.

🚀 Features

🏠 Home page displaying all content

➕ Add new content

✏️ Edit existing content

🗑️ Delete content

ℹ️ About page

📩 Contact page

Clean and responsive UI

SQLite database integration

🛠️ Technologies Used
Layer	Technology
Backend	Python, Flask
Frontend	HTML, CSS
Database	SQLite
ORM	Flask-SQLAlchemy
Version Control	Git
Repository Hosting	GitHub
📂 Project Structure
cms_flask_app/
│
├── app.py                 # Main Flask application
├── models.py              # Database models
├── requirements.txt       # Python dependencies
├── README.md              # Project documentation
├── .gitignore             # Files ignored by Git
│
├── templates/             # HTML templates
│   ├── base.html
│   ├── index.html
│   ├── add_post.html
│   ├── edit_post.html
│   ├── about.html
│   └── contact.html
│
├── static/                # Static files
│   └── style.css
│
└── instance/              # Database folder (ignored in Git)
    └── database.db

⚙️ Installation & Setup

Follow these steps to run the project locally:

1️⃣ Clone the Repository
git clone https://github.com/<your-username>/cms-flask-app.git
cd cms-flask-app

2️⃣ Install Dependencies
pip install -r requirements.txt

3️⃣ Run the Application
python app.py

4️⃣ Open in Browser
http://127.0.0.1:5000

🧪 Functional Flow

User opens the application (Home page)

Existing content is displayed

User can add new content using the Add option

Content can be edited or deleted

Data is stored persistently using SQLite database

🧠 Key Concepts Demonstrated

Flask routing and views

MVC architecture

CRUD operations

Template inheritance (Jinja2)

Database handling with SQLAlchemy

UI styling with CSS

Git and GitHub usage

📸 Screens (Optional)

You can add screenshots of:

-> Home page
<img width="1920" height="1080" alt="Screenshot 2026-01-28 172326" src="https://github.com/user-attachments/assets/44daa9e0-f6e0-4a3b-a5af-96226bd0ddba" />

->Add content page
<img width="1920" height="1080" alt="Screenshot 2026-01-28 175603" src="https://github.com/user-attachments/assets/5065b354-f132-4a18-8250-fa4a2d8330c2" />

->Edit content page
<img width="1920" height="1080" alt="Screenshot 2026-01-28 172342" src="https://github.com/user-attachments/assets/effe077c-d071-4c7d-bff3-ad9f391a848c" />


🧑‍🎓 Academic Use

This project is suitable for:

B.Tech / Engineering case study

Mini project

Flask learning project

Viva and practical exams

Resume project (beginner level)
