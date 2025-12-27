# Online Book Reader System

An object-oriented **Online Book Reader System** implemented in Python, focusing on clean architecture, data structures, and algorithmic efficiency.  
The system supports different user roles and tracks reading sessions, history, and progress.

---

## 🚀 Features

- Admin and Customer roles with role-based operations  
- Session management to track:
  - Last-read page
  - Reading history
  - Reading timestamps
- Efficient book and user management using hash-based data structures
- Modular and extensible architecture using OOP principles
- Reading analytics (most-read books, user activity)

---

## 🧠 Concepts Applied

- Object-Oriented Programming (OOP)
  - Encapsulation
  - Inheritance
  - Polymorphism
- Data Structures & Algorithms
  - Dictionaries for O(1) average-time access
  - Lists / Deques for ordered reading history
  - Separation of concerns across modules

---

## 🏗️ Project Structure

```text
Online-Book-Reader/
│
├── models/
│   ├── book.py          # Book entity
│   └── user.py          # User and roles
│
├── services/
│   ├── library.py       # Book management and search
│   └── analytics.py     # Reading statistics
│
├── core/
│   └── system.py        # Main system logic
│
├── main.py              # Entry point
├── README.md
└── .gitignore
