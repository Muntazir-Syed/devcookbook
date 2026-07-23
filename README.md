# DevCookbook

🚀 Community-driven developer knowledge base built with FastAPI.

## Vision

DevCookbook aims to become an open-source collection of practical programming knowledge that developers can use and contribute to.

Examples include:

- Python recipes
- SQL queries
- Git tips
- Linux commands
- Docker examples
- Regular expressions
- Best practices
- Interview questions
- Common programming errors

## Features

- FastAPI backend
- REST API
- Automatic Swagger documentation
- Simple JSON-based storage
- Beginner-friendly architecture

## Getting Started

### Clone the repository

```bash
git clone https://github.com/<your-username>/devcookbook.git
cd devcookbook
```

### Create a virtual environment

```bash
python -m venv venv
```

### Activate it

Windows:

```bash
venv\Scripts\activate
```

Linux/macOS:

```bash
source venv/bin/activate
```

### Install dependencies

```bash
pip install -r requirements.txt
```

### Run the project

```bash
uvicorn app.main:app --reload
```

Open:

- http://127.0.0.1:8000
- http://127.0.0.1:8000/docs

## Roadmap

- [x] FastAPI setup
- [x] Recipes endpoint
- [ ] Search recipes
- [ ] Add recipes
- [ ] Categories
- [ ] Authentication
- [ ] Database support

## Contributing

Contributions are welcome. Documentation and contribution guidelines will be added soon.

## License

MIT