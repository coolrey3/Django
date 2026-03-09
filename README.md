# Django Project

A Django web application with modern development practices and comprehensive tech debt improvements.

## 🚀 Features

- **Django 4.2 LTS** - Long-term support version
- **CI/CD Pipeline** - Automated testing with GitHub Actions
- **Code Quality** - Linting with Ruff
- **Type Safety** - Type checking with mypy
- **Testing** - Comprehensive test suite with pytest
- **Dependency Management** - Lock file for reproducible builds

## 📋 Prerequisites

- Python 3.10 or higher
- pip (Python package manager)

## 🔧 Installation

1. Clone the repository:
```bash
git clone https://github.com/coolrey3/Django.git
cd Django
```

2. Create a virtual environment:
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. Install dependencies:
```bash
pip install -r requirements-lock.txt
```

4. Run migrations:
```bash
python manage.py migrate
```

5. Create a superuser (optional):
```bash
python manage.py createsuperuser
```

6. Run the development server:
```bash
python manage.py runserver
```

Visit `http://127.0.0.1:8000/` in your browser.

## 🧪 Development

### Running Tests

```bash
# Run all tests
pytest

# Run with coverage
pytest --cov=django_project --cov-report=html

# Run specific test markers
pytest -m unit
pytest -m integration
```

### Code Quality

```bash
# Run linting
ruff check django_project/

# Auto-fix linting issues
ruff check --fix django_project/

# Format code
ruff format django_project/

# Type checking
mypy django_project/
```

### Database

```bash
# Create migrations
python manage.py makemigrations

# Apply migrations
python manage.py migrate

# Create superuser
python manage.py createsuperuser
```

## 📁 Project Structure

```
Django/
├── .github/
│   └── workflows/
│       └── ci.yml           # CI/CD pipeline
├── django_project/
│   ├── blog/                # Blog application
│   ├── django_project/      # Project settings
│   ├── manage.py
│   └── tests/               # Test suite
├── requirements.txt         # Development dependencies (with ranges)
├── requirements-lock.txt    # Locked dependency versions
├── ruff.toml               # Linting configuration
├── mypy.ini                # Type checking configuration
├── pytest.ini              # Test configuration
└── README.md
```

## 🔄 CI/CD Pipeline

The project uses GitHub Actions for continuous integration:

- **Multi-Python Testing** - Tests against Python 3.10, 3.11, and 3.12
- **Automated Linting** - Runs ruff on every push/PR
- **Type Checking** - Runs mypy (soft-fail for gradual adoption)
- **Test Coverage** - Runs pytest with coverage reporting
- **Codecov Integration** - Automatic coverage reporting

## 📝 Development Workflow

1. Create a new branch for your feature:
```bash
git checkout -b feature/your-feature-name
```

2. Make your changes and ensure tests pass:
```bash
pytest
ruff check django_project/
mypy django_project/
```

3. Commit with clear messages:
```bash
git add .
git commit -m "feat: add your feature description"
```

4. Push and create a pull request:
```bash
git push origin feature/your-feature-name
```

## 🛠️ Tech Stack

- **Backend**: Django 4.2
- **Testing**: pytest, pytest-django, pytest-cov
- **Linting**: Ruff
- **Type Checking**: mypy with django-stubs
- **CI/CD**: GitHub Actions

## 📚 Additional Resources

- [Django Documentation](https://docs.djangoproject.com/)
- [pytest Documentation](https://docs.pytest.org/)
- [Ruff Documentation](https://docs.astral.sh/ruff/)
- [mypy Documentation](https://mypy.readthedocs.io/)

## 📄 License

This project is for educational purposes.

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Commit your changes
4. Push to the branch
5. Create a Pull Request

## 📧 Contact

For questions or suggestions, please open an issue on GitHub.
