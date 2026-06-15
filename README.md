# 🍽️ Restaurant Management System

A full-stack Restaurant Management System built using **FastAPI**, **Supabase**, and **Streamlit** with Role-Based Access Control (RBAC).

## 🚀 Live Demo

### Frontend (Streamlit Cloud)
https://restaurantmanagement.streamlit.app

### Backend API (Render)
https://restaurantmanagement-vi41.onrender.com

---

## 📌 Features

### 👨‍💼 Admin Module

- View Dashboard Statistics
- Manage Menu Items
- View All Orders
- Manage Users
- Monitor Revenue

### 👨‍🍳 Staff Module

- Login Authentication
- Create Customer Orders
- View Personal Orders
- Track Order Status
- View Ordered Items

---

## 🛠️ Tech Stack

### Frontend
- Streamlit
- Pandas
- Requests

### Backend
- FastAPI
- Supabase
- Pydantic
- Python Dotenv

### Database
- Supabase PostgreSQL

### Deployment
- Streamlit Cloud
- Render

---

## 📂 Project Structure

```bash
restaurant-management-system/
│
├── backend/
│   ├── main.py
│   ├── database.py
│   ├── requirements.txt
│   └── .env
│
├── frontend/
│   ├── app.py
│   └── requirements.txt
│
└── README.md
```

---

## 🗄️ Database Schema

### Users Table

| Column | Type |
|----------|----------|
| id | Integer |
| name | Text |
| email | Text |
| password | Text |
| role | Text |

### Menu Table

| Column | Type |
|----------|----------|
| id | Integer |
| item_name | Text |
| price | Numeric |

### Orders Table

| Column | Type |
|----------|----------|
| id | Integer |
| user_id | Integer |
| total | Numeric |
| status | Text |

### Order Items Table

| Column | Type |
|----------|----------|
| id | Integer |
| order_id | Integer |
| menu_id | Integer |
| qty | Integer |

---

## ⚙️ Backend Setup

### Clone Repository

```bash
git clone https://github.com/bhargaviraniganta/restaurantmanagement.git
cd restaurantmanagement/backend
```

### Create Virtual Environment

```bash
python -m venv venv
```

### Activate Environment

Linux/Mac:

```bash
source venv/bin/activate
```

Windows:

```bash
venv\Scripts\activate
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

### Create .env File

```env
SUPERBASE_URL=your_supabase_url
SUPERBASE_KEY=your_supabase_key
```

### Run Backend

```bash
uvicorn main:app --reload
```

Backend URL:

```bash
http://127.0.0.1:8000
```

---

## ⚙️ Frontend Setup

Move to frontend directory:

```bash
cd ../frontend
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Update backend URL in app.py:

```python
BASE_URL = "https://your-render-backend-url.onrender.com"
```

Run Streamlit:

```bash
streamlit run app.py
```

Frontend URL:

```bash
http://localhost:8501
```

---

## 🔗 API Endpoints

### Authentication

| Method | Endpoint |
|----------|----------|
| POST | /register |
| POST | /login |

### Menu

| Method | Endpoint |
|----------|----------|
| GET | /menu |
| POST | /menu |
| DELETE | /menu/{item_id} |

### Users

| Method | Endpoint |
|----------|----------|
| GET | /users |
| DELETE | /users/{user_id} |

### Orders

| Method | Endpoint |
|----------|----------|
| POST | /orders |
| GET | /orders/{user_id} |
| GET | /all-orders |
| PUT | /orders/{order_id} |

### Dashboard

| Method | Endpoint |
|----------|----------|
| GET | /admindashboard |

---

## 📸 Screenshots

Add screenshots here after deployment.

### Login Page

```text
Screenshot Here
```

### Admin Dashboard

```text
Screenshot Here
```

### Staff Dashboard

```text
Screenshot Here
```

---

## 🎯 Future Improvements

- JWT Authentication
- Password Hashing
- Role-based API Security
- Inventory Management
- Order Assignment
- Real-time Updates
- Analytics Dashboard
- Email Notifications

---

## 👩‍💻 Author

**Ganta Bhargavi Rani**

Built with ❤️ using FastAPI, Supabase, and Streamlit.
