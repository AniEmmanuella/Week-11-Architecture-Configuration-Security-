Intermediate Week 11 — Application Architecture, Configuration & Security Basics

Project Overview

This project is a Python FastAPI task management service developed for Week 11 of the AI-Native Python Programming Internship (Intermediate Track).

It demonstrates application architecture, separation of concerns, service and repository patterns, environment-based configuration, API authentication, input validation, and basic security practices.

Technologies Used

* Python
* FastAPI
* SQLite
* Pydantic
* Pytest
* Uvicorn
* GitHub Actions

Project Structure

Intermediate_Week_11_Architecture_Config_Security/
│
├── app/
│   ├── __init__.py
│   ├── config.py
│   ├── main.py
│   ├── repository.py
│   └── service.py
│
├── tests/
│   ├── conftest.py
│   ├── test_api.py
│   └── test_service.py
│
├── .github/
│   └── workflows/
│       └── tests.yml
│
├── data/
├── .env
├── .env.example
├── .gitignore
├── requirements.txt
├── ARCHITECTURE.md
├── THREAT_CHECKLIST.md
├── DECISION_RECORD.md
└── README.md

Application Architecture

The application follows a layered architecture:

1. Main/API Layer: Handles HTTP requests and responses.
2. Service Layer: Contains the application’s business logic.
3. Repository Layer: Handles SQLite database operations.
4. Configuration Layer: Manages application settings and environment variables.

This separation makes the application easier to maintain, test, and extend.

Features

* Create new tasks.
* Retrieve all tasks.
* Retrieve individual tasks by ID.
* Mark tasks as completed.
* Protect task endpoints with API-key authentication.
* Validate task titles using Pydantic.
* Store task records in SQLite.
* Manage application configuration through environment variables.
* Handle invalid requests and unauthorized access.

API Endpoints

HTTP Method	Endpoint	Description
GET	/health	Check application health
POST	/tasks	Create a task
GET	/tasks	Retrieve all tasks
GET	/tasks/{task_id}	Retrieve a task by ID
POST	/tasks/{task_id}/complete	Mark a task as completed

Task endpoints require the X-API-Key request header.

Configuration

The project uses environment-based configuration.

The .env.example file provides a configuration template:

APP_ENV=development
DATABASE_PATH=data/tasks.db
SERVICE_API_KEY=replace-with-a-long-random-secret

Create a local .env file and provide your own API key.

Security note: Never commit your actual .env file or expose secret keys in a public repository.

Installation and Setup

Install the dependencies:

python -m pip install -r requirements.txt

Configure the environment in PowerShell:

$env:APP_ENV = "development"
$env:DATABASE_PATH = "data/tasks.db"
$env:SERVICE_API_KEY = "your-test-secret"

Start the application:

python -m uvicorn app.main:app --reload

Open the interactive API documentation:

http://127.0.0.1:8000/docs

Testing

Run the automated tests:

python -m pytest -v

The project includes unit and API tests.

Manual API Verification

The following behaviours were manually verified through FastAPI Swagger documentation:

Test	Expected Result	Outcome
Health check	200 OK	Passed
Create task with valid API key	201 Created	Passed
Retrieve all tasks	200 OK	Passed
Retrieve task by ID	200 OK	Passed
Complete a task	Successful response	Passed
Invalid API key	401 Unauthorized	Passed
Empty task title	422 Unprocessable Entity	Passed

Security Considerations

* API-key authentication protects task endpoints.
* Pydantic validates incoming task data.
* Environment variables keep configuration separate from application code.
* SQLite operations use parameterised queries.
* The threat checklist documents potential risks and mitigations.

See THREAT_CHECKLIST.md for additional security considerations.

Supporting Documentation

* ARCHITECTURE.md — Architecture and application data flow.
* THREAT_CHECKLIST.md — Security risks and mitigations.
* DECISION_RECORD.md — Architecture decisions and trade-offs.
* .env.example — Configuration template.

Limitations and Future Improvements

This is a learning project and is not intended for production deployment without further security and operational improvements.

Possible improvements include:

* Stronger user authentication and authorisation.
* HTTPS deployment.
* Rate limiting.
* Improved operational logging.
* Database migration management.
* Dependency vulnerability scanning.

Conclusion

This project demonstrates how to structure a maintainable Python backend service using layered architecture, environment-based configuration, database persistence, API-key authentication, and input validation.