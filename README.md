leave-management-system/
│
├── backend/
│   ├── main.py
│   ├── crud.py
│   ├── models.py
│   ├── database.py
│   └── schemas.py
│
├── frontend/
│   └── streamlit_app.py
│
├── requirements.txt
├── README.md
├── .gitignore
└── screenshots/
    ├── home.png
    ├── apply_leave.png

2. CLEAN .gitignore
venv/
__pycache__/
*.pyc
.env
*.db
.DS_Store
# 🚀 Leave Management System

A full-stack Leave Management System built using FastAPI, Streamlit, and PostgreSQL.

---

## 📌 Features

- 👤 Employee Management
- 📝 Apply Leave
- ✅ Approve / Reject Leave
- 🚫 Prevent Overlapping Leave Requests
- 📊 View All Leave Records

---

## 🛠️ Tech Stack

- **Backend:** FastAPI
- **Frontend:** Streamlit
- **Database:** PostgreSQL
- **ORM:** SQLAlchemy

---

## 📂 Project Structure
leave-management-system/
│
├── backend/
├── frontend/
├── README.md
├── requirements.txt

---

## ⚙️ Setup Instructions

### 1️⃣ Clone Repository
git clone https://github.com/your-username/leave-management-system.git

cd leave-management-system

---

### 2️⃣ Create Virtual Environment
python -m venv venv
venv\Scripts\activate


---

### 3️⃣ Install Dependencies


pip install -r requirements.txt


---

### 4️⃣ Run Backend (FastAPI)


uvicorn backend.main:app --reload


📍 API Docs:
http://127.0.0.1:8000/docs

---

### 5️⃣ Run Frontend (Streamlit)


streamlit run frontend/streamlit_app.py


📍 App:
http://localhost:8501

---

## 🔥 API Endpoints

| Method | Endpoint | Description |
|-------|--------|------------|
| POST | /employees/ | Create Employee |
| GET | /employees/ | Get All Employees |
| POST | /leave/ | Apply Leave |
| PUT | /leave/{id}/approve | Approve Leave |
| PUT | /leave/{id}/reject | Reject Leave |
| GET | /leaves/ | View All Leaves |

---

## 🧠 Business Logic

- Prevents overlapping leave requests for same employee
- Handles duplicate entries
- Provides proper error handling using HTTPException

---

## 📸 Screenshots

_Add your app screenshots here_

---

## 📌 Future Improvements

- 🔐 Authentication (Login System)
- 📊 Dashboard Analytics
- 📧 Email Notifications
- 🌐 Deployment (Render / Streamlit Cloud)

---

## 🙌 Author

**Mounika**

---

## ⭐ Give a Star

If you like this project, give it a ⭐ on GitHub!
🚀 4. ADD SCREENSHOTS (IMPORTANT 🔥)
Take screenshots of:
Add Employee page
Apply Leave page
View Leaves
Save in:
screenshots/
Update README:
## 📸 Screenshots

![Home](screenshots/home.png)
![Apply Leave](screenshots/apply_leave.png)
🚀 5. UPDATE REQUIREMENTS

Run:

pip freeze > requirements.txt
🚀 6. FINAL PUSH
git add .
git commit -m "Updated project structure and README"
git push
