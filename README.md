
# Flask REST API Microservice

A lightweight containerized REST API application developed using Python, Flask and Docker.

The project demonstrates backend development, REST API routing, JSON responses, query parameter handling, HTTP status codes and containerized application deployment through employee, product, weather and student result services.

## Project Objectives

- Develop lightweight REST APIs using Flask.
- Implement multiple service categories within a backend application.
- Handle HTTP GET requests and query parameters.
- Return structured JSON responses.
- Implement resource-not-found error handling.
- Containerize a Python application using Docker.
- Demonstrate portable backend application execution.

## Features

- Employee information retrieval
- Multiple employee records retrieval
- Product lookup using product ID
- Product price and stock information
- Simulated weather information
- Student result lookup using roll number
- Student marks and grade retrieval
- Default query parameter values
- HTTP 404 error handling
- JSON-based API responses
- Docker containerization

## Technology Stack

| Component | Technology |
|---|---|
| Programming Language | Python |
| Local Python Version | 3.14.3 |
| Docker Python Version | 3.11 |
| Backend Framework | Flask 3.1.3 |
| API Architecture | REST |
| Response Format | JSON |
| Containerization | Docker |
| Data Storage | Python Dictionaries and Lists |
| Development Environment | VS Code |
| Version Control | Git and GitHub |

## System Architecture

```mermaid
flowchart TD
    A[Client - Browser or API Testing Tool] --> B[HTTP GET Request]
    B --> C[Flask REST API]

    subgraph Docker Container
        C --> D[Employee Service]
        C --> E[Product Service]
        C --> F[Weather Service]
        C --> G[Student Result Service]

        D --> H[In-Memory Sample Data]
        E --> H
        F --> H
        G --> H
    end

    H --> I[JSON Response]
    I --> J[HTTP 200 or 404]
    J --> A
```

## API Documentation

Base URL:

http://localhost:5000

### Available Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | /employee | Retrieve a single employee |
| GET | /employees | Retrieve all employee records |
| GET | /product | Retrieve product information |
| GET | /weather | Retrieve simulated weather information |
| GET | /result | Retrieve student examination results |

### 1. Employee Service

Endpoint:

GET /employee

Example response:

```json
{
    "id": 1,
    "name": "John",
    "department": "CSE",
    "salary": 50000
}
```

### 2. Employee List Service

Endpoint:

GET /employees

Example response:

```json
[
    {
        "id": 1,
        "name": "John",
        "department": "CSE",
        "salary": 50000
    },
    {
        "id": 2,
        "name": "Priya",
        "department": "AI",
        "salary": 55000
    },
    {
        "id": 3,
        "name": "Rahul",
        "department": "ECE",
        "salary": 48000
    }
]
```

### 3. Product Service

Endpoint:

GET /product?id=2

Query parameter:

| Parameter | Type | Default |
|---|---|---|
| id | Integer | 1 |

Example response:

```json
{
    "id": 2,
    "name": "Mouse",
    "price": 800,
    "stock": 50
}
```

Available product IDs:

| ID | Product | Price | Stock |
|---|---|---|---|
| 1 | Laptop | 65000 | 25 |
| 2 | Mouse | 800 | 50 |
| 3 | Keyboard | 1500 | 30 |

If a product does not exist:

GET /product?id=99

HTTP Status: 404 Not Found

```json
{
    "error": "Product not found"
}
```

### 4. Weather Service

Endpoint:

GET /weather

Example response:

```json
{
    "city": "Pune",
    "temperature": "28°C",
    "condition": "Cloudy"
}
```

The weather information is static sample data.
It is not retrieved from a live weather API.

### 5. Student Result Service

Endpoint:

GET /result?roll=102

Query parameter:

| Parameter | Type | Default |
|---|---|---|
| roll | String | 101 |

Example response:

```json
{
    "roll": "102",
    "name": "Priya",
    "marks": 92,
    "grade": "A+"
}
```

Available student records:

| Roll Number | Name | Marks | Grade |
|---|---|---|---|
| 101 | John | 85 | A |
| 102 | Priya | 92 | A+ |
| 103 | Rahul | 76 | B+ |

If a student does not exist:

GET /result?roll=999

HTTP Status: 404 Not Found

```json
{
    "error": "Student not found"
}
```

## HTTP Status Codes

| Status Code | Description |
|---|---|
| 200 OK | Successful resource retrieval |
| 404 Not Found | Requested resource does not exist |
| 405 Method Not Allowed | Unsupported HTTP method |

## Project Structure

```text
flask-rest-api-microservice/
├── app.py
├── Dockerfile
├── requirements.txt
├── .gitignore
├── .dockerignore
└── README.md
```

The virtual environment is excluded from version control.

## Installation and Local Execution

### 1. Clone the Repository

```bash
git clone https://github.com/pratikshapawar681/flask-rest-api-microservice.git
cd flask-rest-api-microservice
```

### 2. Create a Virtual Environment

```bash
python -m venv venv
```

Activate on Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

Activate on Linux or macOS:

```bash
source venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Run the Flask Application

```bash
python app.py
```

The application listens on port 5000.

Test an available endpoint:

http://localhost:5000/employee

The root URL is not configured as an endpoint.

## Docker Deployment

The project includes a Dockerfile that defines:

- Python 3.11 base image
- Application working directory
- Python dependency installation
- Application source code
- Port 5000 exposure
- Flask application startup command

### 1. Build the Docker Image

```bash
docker build -t flask-rest-api-microservice .
```

### 2. Run the Docker Container

```bash
docker run --rm -p 5000:5000 flask-rest-api-microservice
```

### 3. Access the API

http://localhost:5000/employees

### 4. View Running Containers

```bash
docker ps
```

### 5. Stop the Container

```bash
docker stop <container_id>
```

## API Testing

The API can be tested using a web browser,
Postman, cURL or PowerShell.

Example cURL commands:

```bash
curl http://localhost:5000/employee
curl http://localhost:5000/employees
curl "http://localhost:5000/product?id=2"
curl http://localhost:5000/weather
curl "http://localhost:5000/result?roll=102"
```

Error-handling tests:

```bash
curl -i "http://localhost:5000/product?id=99"
curl -i "http://localhost:5000/result?roll=999"
```

## Key Learning Outcomes

- Flask application development
- REST API design
- HTTP request handling
- Query parameter processing
- JSON serialization
- HTTP status codes
- Backend error handling
- Docker image creation
- Container networking and port mapping
- Dependency management
- Git version control

## Limitations

- Uses static sample data.
- No persistent database is connected.
- Only GET-based resource retrieval is implemented.
- Create, update and delete operations are not implemented.
- Authentication and authorization are not implemented.
- Weather information is simulated.
- All service categories run within one Flask application.
- Uses the Flask development server rather than a production WSGI server.

## Future Enhancements

- Implement complete CRUD operations.
- Integrate PostgreSQL or SQLite.
- Add JWT-based authentication.
- Integrate a real-time weather API.
- Implement input validation.
- Add automated API tests using Pytest.
- Add Swagger or OpenAPI documentation.
- Separate services into independently deployed containers.
- Implement Docker Compose orchestration.
- Configure a production WSGI server.
- Implement CI/CD using GitHub Actions.

## Author

Pratiksha Pawar

B.Tech Computer Science and Engineering
Artificial Intelligence and Edge Computing
MIT ADT University, Pune

GitHub: https://github.com/pratikshapawar681

## Disclaimer

This project is an educational backend development
and containerization prototype using sample data.
It is intended to demonstrate REST API fundamentals
and Docker-based application deployment.
