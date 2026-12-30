# CHAPTER 1 || EXPLANATION OF STRUCTURE FILE || CHAPTER 1 

This is a structure file that defines architectural methodologies that were decided for this project, it should be taken as a general guideline and it should evolve in time with the project. It can be flexible in implementation. 


# CHAPTER 2 || PRO/CONS || CHAPTER 2

Pros
- Good separation of concerns with clear responsibility between layers
- Great maintainability, since changes to any part of the project avoids having unrelated side-effects
- Reusability, the services and UI components can be easily reusd across the project
- Scalability - The modularity of the project offers greater scalability , avoiding monoliths helps us develop sustainably
- Readability and intuitivity - Working on this project offers an intuitive experience in data flows, responsibilities and what to expect from the program 


Cons 
- Possible overengineering - since it's a small application , such a structure just demonstrates scalability, this amount of layering introduces unnecesary complexity for the current state
- Navigation overload - some changes might make the developer navigate through many files


# CHAPTER 3 || FILE STRUCTURE || CHAPTER 3 

```bash
├── backend/
│   ├── main.py                       # Application entry point
│   ├── requirements.txt              # Python dependencies
│   │
│   ├── controllers/                  # HTTP routes and request handling
│   │
│   ├── models/                       # Application data models
│   │   ├── model_certifications.py
│   │   └── model_users.py
│   │
│   ├── services/                     # Business logic
│   │   ├── certifications/
│   │   │   └── certifications_service.py
│   │   └── users/
│   │       └── users_service.py
│   │
│   ├── database/                     # Data access and persistence
│   │   ├── parsing/
│   │   │   ├── read_data.py
│   │   │   └── write_data.py
│   │   └── storage/
│   │       ├── certifications.xlsx
│   │       └── users.xlsx
│   │
│   ├── interface/                    # Presentation layer
│   │   ├── general_components/
│   │   │   ├── button/
│   │   │   │   └── custom_button.py
│   │   │   ├── dropdown/
│   │   │   │   └── custom_dropdown.py
│   │   │   ├── input/
│   │   │   │   └── custom_input_box.py
│   │   │   ├── label/
│   │   │   │   └── custom_label.py
│   │   │   └── structured_data/
│   │   │       └── table/
│   │   │           └── custom_table_display.py
│   │   │
│   │   └── pages/
│   │       └── main_page/
│   │           ├── handlers/
│   │           │   ├── certifications_table_display_handler.py
│   │           │   └── users_dropdown_selector_handler.py
│   │           └── main_page.py
│   │
│   ├── tests/                        # Automated tests
│   │   └── unit/
│   │       └── test_routes.py
│   │
│   └── utils/                        # Shared utilities and constants
│       └── consts/
│           └── FILE_PATH_STORAGE_CONSTS.py
│
├── README.md                         # Project overview and setup
├── REQUIREMENTS.md                   # Functional and technical requirements
└── STRUCTURE.md                      # Architecture documentation
```

# CHAPTER 4 || FINAL NOTES || CHAPTER 4 

- Consts have to be declared under /utils/consts and imported within the application to avoid having mismatches 
- Controller directory is currently empty, but it will be populated, a decisition to keep the existing endpoints in main.py was done only for this stage of the project to ease the review process
