# ⚡ Jujutsu Kaisen (JJK) Interactive Wiki

A premium, interactive, and community-driven encyclopedia for the world of Jujutsu Kaisen. This project features a modern dark aesthetic, dynamic character categorization, and a robust content suggestion system.

## ✨ Core Features

### 🎨 Visuals & Design
- **Modern Dark Theme**: A sleek, high-end JJK-themed aesthetic using glassmorphism, gradients, and custom micro-animations.
- **Responsive Layout**: Optimized for all devices, from desktop to mobile.
- **JJK Branding**: Custom color palette inspired by cursed energy, featuring rich purples, cyans, and deep shadows.

### 👤 User Authentication & Community
- **Secure Registration & Login**: Custom-themed authentication pages.
- **Content Suggestion System**: Logged-in users can suggest edits to any field (Description, Abilities, etc.) on detail pages.
- **My Suggestions Dashboard**: Users can track the status of their contributions (Pending, Approved, Rejected).

### 🥋 Interactive Character Profiles
- **Categorized Lists**: Characters are grouped by role (Sorcerers, Curses, Curse Users) and sorted by Grade (Special Grade down to Grade 4).
- **Expandable Techniques**: Interactive sections for Cursed Techniques with smooth animations and detailed descriptions.
- **Domain Expansions**: Dedicated sections for Domain Expansions with unique visual highlighting.

### 🛠️ Admin Approval Workflow
- **Custom Admin Interface**: A themed admin panel for managing wiki content.
- **Suggestion Approval Tool**: Admins can review user-submitted edits, with a visual diff of changes.
- **Automated Updates**: Once an admin clicks "Approve", the site content is automatically updated in real-time.

---

## 🚀 Setup & Installation

### 1. Prerequisite
- Python 3.8+
- pip

### 2. Environment Setup
Clone the project and set up a virtual environment:
```powershell
python -m venv dj_env
.\dj_env\Scripts\activate
pip install django
```

### 3. Database Initialization
Run migrations and load the initial JJK data:
```powershell
python manage.py makemigrations core
python manage.py migrate
python manage.py load_data
```

### 4. Create Administrative Account
To review content suggestions and manage the database:
```powershell
python manage.py createsuperuser
```

### 5. Start the Server
```powershell
python manage.py runserver
```

---

## 📂 Project Structure

- `core/`: Main application logic.
  - `models.py`: Defines Characters, Techniques, Events, and the Suggestion system.
  - `views.py`: Function-based and Class-based views for rendering content and handling forms.
  - `admin.py`: Custom admin workflow for suggestion approval.
- `static/css/`: Custom design system (`styles.css`).
- `templates/`: JJK-themed HTML templates.
- `jjk_wiki/`: Project configuration and URL routing.

## 🛠️ Tech Stack
- **Backend**: Django (Python)
- **Frontend**: HTML5, Vanilla CSS3 (Custom Design System), JavaScript (ES6+)
- **Database**: SQLite3
- **Design Principles**: Glassmorphism, Responsive Web Design, Functional Programming.

---
*Created for Jujutsu Kaisen fans to build a living encyclopedia.* ⚡
