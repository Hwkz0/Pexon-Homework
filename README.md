# CHAPTER 1 || PROJECT PRESENTATION || CHAPTER 1 

This project is a starting point for a certification centralization platform for employees, users can access the application and input their certifications, which in turn are stored under the corresponding user profile. 

# CHAPTER 2 || USEFUL COMMANDS FOR RUNNING THE PROJECT || CHAPTER 2 
## First run only:

```bash
python -m venv .venv
```

```bash
pip install -r requirements.txt
```

## End of commants first run only

Starting the virtual environment 

### Linux
```bash
source .venv/bin/activate
```

### Windows
```bash
.\.venv\Scripts\Activate.ps1
```

Starting the project
```bash
python main.py
```

Running test suite
```bash
python -m pytest -v 
```

Running linter
```bash
ruff check
```

# CHAPTER 3 || TECHNOLOGY STACK || CHAPTER 3 

Backend

    - Python version - 3.14.10 

    - Flask version - 3.1.3

    - Openpyxl version - 3.1.5

    - Pytest version - 9.2.0




# CHAPTER 4 || PROPOSED NEXT STEPS || CHAPTER 4 

Definition of user/certificate model structures for example if we want to store certificate expiration date, user role or such.

User management system with functionality to add , update, edit or delete users.

General CRUD for certifications, to allow users to edit delete and update their certifications.

A interface that follows the branding styles incorporating colors, icons fonts and any particularities of the brand.

