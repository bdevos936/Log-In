# Microservice 1 – Login 

## Description

This microservice provides a REST API that allows other programs to:

- Add a new user
- Login an existing user
- Validate a JWT token
- Logout an existing user

It is responsible for 

All communication occurs over HTTP using JSON.

Base URL (local development):

```
http://localhost:5000
```

---

# Communication Contract

Endpoints that require authentication require the following header:

```
Authorization: Bearer <token>
```

All requests and responses use:

```
Content-Type: application/json
```

---


# Endpoint 1 – REGISTER user

## Request

```
POST /register
```

## Required JSON Body

```json
{
  "first_name": "Michael",
  "last_name": "Scott",
  "dob": "03-15-1964",
  "email": "mScott@aol.com",
  "password": "password"
}
```

## Successful Response (201 Created)

```json
{
  "success": true,
  "message": "User created successfully!",
  "record": {
    "first_name": "Michael",
    "last_name": "Scott",
    "dob": "03-15-1964",
    "email": "mScott@aol.com"
  }
}
```

---

# Endpoint 2 – LOGIN user

## Request

```
POST /login
```

## Required JSON Body

```json
{
  "email": "mScott@aol.com",
  "password": "password"
}
```

## Successful Response (200 OK)

```json
{
  "message": "Login successful",
  "token": "<JWT_TOKEN>",
  "record": {
    "first_name": "Michael",
    "last_name": "Scott",
    "dob": "03-15-1964",
    "email": "mScott@aol.com"
  }
}
```

---

# Endpoint 3 – CHECK token

## Request

```
GET /check_token
```

## Successful Response (200 OK)

```json
{
    "email": "mScott@aol.com"
}
```

---

# Endpoint 4 – LOGOUT user

## Request

```
POST /logout
```

## Successful Response (200 OK)

```json
{
  "message": "Logged out successfully."
}
```

---

# How to Programmatically REQUEST Data

## Using Python (requests library)

### REGISTER

```python
import requests

url = "http://127.0.0.1:5000/register"

data = {
  "first_name": "Michael",
  "last_name": "Scott",
  "dob": "03-15-1964",
  "email": "mScott@aol.com",
  "password": "password"
}

response = requests.post(url, json=data)
print(response.status_code)
print(response.json())
```

### LOGIN

```python
import requests

url = "http://127.0.0.1:5000/login"

data = {
  "email": "mScott@aol.com",
  "password": "password"
}

response = requests.post(url, json=data)
print(response.status_code)
print(response.json())
```

### CHECK TOKEN

```python
# MUST be logged in FIRST
import requests

url = "http://127.0.0.1:5000/check_token"
token = resp.json().get("token")
headers = {"Authorization": f"Bearer {token}"}

response = requests.get(url, headers=headers)
print(response.status_code)
print(response.json())
```

### LOGOUT

```python
import requests

url = "http://127.0.0.1:5000/logout"
token = resp.json().post("token")
headers = {"Authorization": f"Bearer {token}"}

response = requests.get(url, headers=headers)
print(response.status_code)
print(response.json())
```

---

# How to Programmatically RECEIVE Data

All responses are returned as JSON.

To receive and use the response:

1. Check the HTTP status code.
2. Parse the JSON.
3. Use the `record` or `message` field.

## LOGIN Example (Python)

```python
import requests

url = "http://127.0.0.1:5000/login"

payload = {
  "email": "mScott@aol.com",
  "password": "password"
}

response = requests.post(url, json=payload)

data = response.json()
if response.status_code == 200:
    print("Success:", data["message"])
    record = data.get("record")
    print("Record returned:", record)
else:
    print("Failure:", data["message"], response.status_code)
```

---

# UML Sequence Diagram – REGISTER Flow

```mermaid
sequenceDiagram
    participant Program_Making_Request
    participant Login_Microservice
    participant Database

    Program_Making_Request->>Login_Microservice: POST /register
    Login_Microservice->>Database: Check if email exists
    Database-->>Login_Microservice: Email exists? No
    Login_Microservice->>Database: Insert new user
    Database-->>Login_Microservice: Confirm insert
    Login_Microservice-->>Program_Making_Request: 201 OK
```

---

# UML Sequence Diagram – LOGIN Flow

```mermaid
sequenceDiagram
    participant Program_Making_Request
    participant Login_Microservice
    participant Database

    Program_Making_Request->>Login_Microservice: POST /login
    Login_Microservice->>Database: Find user by email
    Database-->>Login_Microservice: Return user record
    Login_Microservice->>Login_Microservice: Verify password
    Login_Microservice->>Login_Microservice: Generate JWT token
    Login_Microservice-->>Program_Making_Request: 200 OK
```

---

# UML Sequence Diagram – CHECK TOKEN Flow

```mermaid
sequenceDiagram
    participant Program_Making_Request
    participant Login_Microservice
    participant Blacklist

    Program_Making_Request->>Login_Microservice: GET /check_token
    Login_Microservice->>Blacklist: Check if token revoked
    Blacklist-->>Login_Microservice: Token valid
    Login_Microservice->>Login_Microservice: Decode JWT
    Login_Microservice-->>Program_Making_Request: 200 OK
```

---

# UML Sequence Diagram – LOGOUT Flow

```mermaid
sequenceDiagram
    participant Program_Making_Request
    participant Login_Microservice
    participant Blacklist

    Program_Making_Request->>Login_Microservice: POST /logout
    Login_Microservice->>Blacklist: Add token to blacklist
    Blacklist-->>Login_Microservice: Confirm addition
    Login_Microservice-->>Program_Making_Request: 200 OK
```
