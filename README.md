# PersonalBlogWebApp

PersonalBlogWebApp is a Django blog application built as part of a backend development portfolio project. It demonstrates key concepts in Django, including templating, form handling, session-based authentication, and CRUD operations without using a REST API.

This project aligns with the requirements outlined in the [personal blog assignment](https://roadmap.sh/projects/personal-blog)

---

## 🚀 Features

### 🤝 Guest (Public) Views
- **Home Page:** Lists all published articles with titles and dates
- **Article Detail Page:** Shows full content of each article

### 🔒 Admin (Custom Backend) Views
Built outside Django’s built-in admin:

- **Admin Dashboard (`/dashboard/`):**
  Lists all articles with options to Add, Edit, and Delete

- **Add New Article (`/new/`):**
  Form for creating articles using Django ModelForms

- **Edit Article (`/article/<id>/edit/`):**
  Pre-filled form for updating existing articles

- **Delete Article (`/article/<id>/delete/`):**
  Deletes articles safely via POST

### 🔒 Basic Authentication
- **Custom login page** with a hardcoded username/password
- Session-based admin authentication
- Admin routes redirect to login if not authenticated



## 🛠 Setup & Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/asmamousa/PersonalBlogWebApp.git
   cd PersonalBlogWebApp
   ```

2. **Create a virtual environment**
   ```bash
   python -m venv venv
   source venv/bin/activate   # macOS/Linux
   venv\Scripts\activate      # Windows
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Apply migrations**
   ```bash
   python manage.py makemigrations
   python manage.py migrate
   ```

5. **Run server**
   ```bash
   python manage.py runserver
   ```

6. **Open in browser**
   ```
   http://127.0.0.1:8000/home/
   ```

---

##  Admin Login (Custom)

This project uses a **simple hardcoded admin login**:

- **Username:** `John Smith`
- **Password:** `admin123`

Login page:  
```
http://127.0.0.1:8000/login/
```

Once logged in, you can access the admin dashboard at:  
```
http://127.0.0.1:8000/dashboard/
```

---

## 📌 Routes Summary

| Path                    | Purpose |
|-------------------------|---------|
| `/home/`                | Public blog listing |
| `/article/<id>/`        | View article detail |
| `/login/`               | Admin login |
| `/dashboard/`           | Custom admin dashboard |
| `/new/`                 | Add new article |
| `/article/<id>/edit/`   | Edit article |
| `/article/<id>/delete/` | Delete article |

