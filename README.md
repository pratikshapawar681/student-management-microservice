
# Student Management Microservice

A lightweight containerized REST API application developed using Python, Flask and Docker.

The project demonstrates microservice fundamentals, backend development, REST API routing, JSON responses, query parameter handling and HTTP error handling through employee, product, weather and student result services.

## Project Objectives

- Develop REST APIs using Python and Flask.
- Implement multiple logical services within a backend application.
- Handle HTTP requests and query parameters.
- Return structured JSON responses.
- Implement resource-not-found error handling.
- Containerize the application using Docker.
- Demonstrate portable backend application deployment.

## Features

- Single employee information retrieval
- Multiple employee records retrieval
- Product lookup using product ID
- Product price and stock information
- Simulated weather information
- Student result lookup using roll number
- Student marks and grade retrieval
- Default query parameter handling
- HTTP 404 error handling
- Structured JSON responses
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
| Data Storage | Python Dictionaries and Lists |
| Containerization | Docker |
| Development Environment | VS Code |
| Version Control | Git and GitHub |

## System Architecture

```mermaid
flowchart TD
    A[Client - Browser or Postman] --> B[HTTP GET Request]

    subgraph Docker Container
        B --> C[Flask Application - Port 5000]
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

## Service Modules

| Service | Functionality |
|---|---|
| Employee Service | Retrieves employee information and employee lists |
| Product Service | Retrieves product details using product ID |
| Weather Service | Returns simulated weather information |
| Student Result Service | Retrieves student marks and grades using roll number |

## API Documentation

Base URL:

http://localhost:5000

### Available Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | /employee | Retrieve a single employee |
| GET | /employees | Retrieve all employee records |
| GET | /product?id=2 | Retrieve product details |
| GET | /weather | Retrieve simulated weather information |
| GET | /result?roll=102 | Retrieve student results |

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

Query parameters:

| Parameter | Type | Default Value |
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

Available products:

| ID | Product | Price | Stock |
|---|---|---|---|
| 1 | Laptop | 65000 | 25 |
| 2 | Mouse | 800 | 50 |
| 3 | Keyboard | 1500 | 30 |

Error-handling example:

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

This endpoint returns static sample weather information.
It does not use a live weather API.

### 5. Student Result Service

Endpoint:

GET /result?roll=102

Query parameters:

| Parameter | Type | Default Value |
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

Error-handling example:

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
student-management-microservice/
├── app.py
├── Dockerfile
├── requirements.txt
├── .gitignore
├── .dockerignore
└── README.md
```

### File Description

| File | Description |
|---|---|
| app.py | Flask application and REST API endpoints |
| Dockerfile | Docker image configuration |
| requirements.txt | Version-pinned Python dependencies |
| .gitignore | Excludes virtual environments and unnecessary files |
| .dockerignore | Excludes unnecessary Docker build files |
| README.md | Project documentation |

## Installation and Local Execution

### Prerequisites

- Python
- pip
- Git
- Docker Desktop (optional for local execution)

### Step 1: Clone the Repository

```bash
git clone https://github.com/pratikshapawar681/student-management-microservice.git
cd student-management-microservice
```

### Step 2: Create a Virtual Environment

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

### Step 3: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 4: Run the Application

```bash
python app.py
```

The application listens on port 5000.

Open the following URL in a browser:

http://localhost:5000/employee

Note: The root URL is not configured as an API endpoint.

## Docker Deployment

The application includes a Dockerfile configured with:

- Python 3.11 base image
- Application working directory
- Python dependency installation
- Application source code
- Port 5000 exposure
- Flask application startup command

### Step 1: Build the Docker Image

```bash
docker build -t student-management-microservice .
```

### Step 2: Run the Docker Container

```bash
docker run --rm -p 5000:5000 student-management-microservice
```

### Step 3: Access the Application

http://localhost:5000/employees

### Step 4: View Running Containers

```bash
docker ps
```

### Step 5: Stop the Container

```bash
docker stop <container_id>
```

## API Testing

The application can be tested using a web browser,
Postman or cURL.

### Successful Request Examples

```bash
curl http://localhost:5000/employee

curl http://localhost:5000/employees

curl "http://localhost:5000/product?id=2"

curl http://localhost:5000/weather

curl "http://localhost:5000/result?roll=102"
```

On Windows PowerShell, use curl.exe if curl is
mapped to Invoke-WebRequest.

### Error-Handling Tests

```bash
curl -i "http://localhost:5000/product?id=99"

curl -i "http://localhost:5000/result?roll=999"
```

### Expected Test Results

| Test Case | Expected Result | HTTP Status |
|---|---|---|
| Retrieve employee | Employee JSON object | 200 |
| Retrieve employees | Employee JSON array | 200 |
| Valid product ID | Product information | 200 |
| Invalid product ID | Product not found | 404 |
| Retrieve weather | Simulated weather information | 200 |
| Valid student roll number | Student result | 200 |
| Invalid student roll number | Student not found | 404 |

## Key Learning Outcomes

- Python backend application development
- Flask framework fundamentals
- REST API development
- HTTP request handling
- JSON serialization
- Query parameter processing
- HTTP status codes
- Backend error handling
- Microservice architecture fundamentals
- Docker containerization
- Container networking and port mapping
- Python dependency management
- Git and GitHub version control

## Limitations

- Uses static sample data.
- No persistent database is connected.
- Only GET-based resource retrieval is implemented.
- Complete CRUD operations are not implemented.
- Authentication and authorization are not implemented.
- Weather information is simulated.
- All services run within a single Flask application.
- Uses the Flask development server rather than a
  production WSGI server.

## Future Enhancements

- Implement complete student CRUD operations.
- Integrate PostgreSQL or SQLite.
- Add student attendance management.
- Add JWT-based authentication and authorization.
- Integrate a real-time weather API.
- Improve input validation.
- Implement automated testing using Pytest.
- Add Swagger or OpenAPI documentation.
- Separate services into independently deployed containers.
- Implement Docker Compose orchestration.
- Configure a production WSGI server.
- Implement CI/CD using GitHub Actions.

## Author

**Pratiksha Pawar**

B.Tech Computer Science and Engineering

Specialization: Artificial Intelligence and Edge Computing

MIT ADT University, Pune

GitHub: https://github.com/pratikshapawar681

## Disclaimer

This project is an educational backend development
and containerization prototype using sample data.

It demonstrates REST API fundamentals, logical service
organization and Docker-based application deployment.
