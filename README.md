# 🍳 DevCookbook

> **Community-driven developer knowledge base built with FastAPI.**

DevCookbook is an open-source backend project that aims to become a central place for practical developer knowledge. Instead of searching through dozens of websites, developers can access curated programming recipes, interview questions, common errors, best practices, and learning resources through a simple API.

Our goal is to build a repository where every developer—from beginners to experienced engineers—can make meaningful contributions.

---

## ✨ Vision

Build the world's most community-driven developer knowledge API.

We believe every developer has something valuable to share:

* A useful Python snippet
* A Git trick
* A SQL query
* A Docker command
* A debugging tip
* An interview question
* A common error and its solution

Even a single contribution can help thousands of developers.

---

## 🚀 Features

* FastAPI backend
* RESTful API
* Automatic Swagger/OpenAPI documentation
* JSON-based data storage (initial version)
* Modular project structure
* Beginner-friendly architecture
* Designed for open-source collaboration

---

## 📁 Project Structure

```text
devcookbook/
├── app/
├── docs/
├── examples/
├── scripts/
├── tests/
├── .github/
├── README.md
├── CONTRIBUTING.md
├── ROADMAP.md
├── CHANGELOG.md
├── SECURITY.md
└── requirements.txt
```

---

## ⚙️ Getting Started

### 1. Clone the repository

```bash
git clone https://github.com/<your-username>/devcookbook.git
cd devcookbook
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

### 3. Activate it

**Windows**

```bash
venv\Scripts\activate
```

**Linux/macOS**

```bash
source venv/bin/activate
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Run the application

```bash
uvicorn app.main:app --reload
```

---

## 📖 API Documentation

After starting the server, open:

Swagger UI

```
http://127.0.0.1:8000/docs
```

ReDoc

```
http://127.0.0.1:8000/redoc
```

---

## 🗺️ Roadmap

* [x] FastAPI project setup
* [x] Recipes endpoint
* [ ] Categories
* [ ] Search API
* [ ] Tags
* [ ] Authentication
* [ ] PostgreSQL support
* [ ] Contribution dashboard
* [ ] Public API

For detailed plans, see **ROADMAP.md**.

---

## 🤝 Contributing

We welcome contributions of all sizes.

You can help by:

* Adding new recipes
* Improving documentation
* Reporting bugs
* Suggesting features
* Writing tests
* Improving API endpoints

Please read **CONTRIBUTING.md** before opening a Pull Request.

---

## 🔒 Security

If you discover a security issue, please follow the instructions in **SECURITY.md**.

---

## 📜 License

This project is licensed under the MIT License.

See the **LICENSE** file for details.

---

## ⭐ Support the Project

If you find DevCookbook useful:

* ⭐ Star the repository
* 🍴 Fork the project
* 🐞 Report bugs
* 💡 Suggest new features
* 🤝 Contribute code or documentation

Every contribution helps make DevCookbook better for the developer community.
