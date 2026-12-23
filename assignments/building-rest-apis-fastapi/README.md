# 📘 Assignment: Building REST APIs with FastAPI

## 🎯 Objective

Build and test a RESTful API with FastAPI that creates, retrieves, updates, and deletes data using HTTP methods and request validation.

## 📝 Tasks

### 🛠️ Set Up the FastAPI Application

#### Description
Create a FastAPI application that serves as the starting point for a simple API.

#### Requirements
Completed program should:

- Import and initialize a `FastAPI` application.
- Define a Pydantic model for the data the API manages.
- Start successfully with Uvicorn.
- Provide interactive API documentation at `/docs`.

### 🛠️ Implement API Routes

#### Description
Add routes that allow users to read and modify a collection of items.

#### Requirements
Completed program should:

- Return a list of items with a `GET` request to `/items`.
- Return one item by ID with `GET /items/{item_id}`.
- Create an item with `POST /items`.
- Update an item with `PUT /items/{item_id}`.
- Delete an item with `DELETE /items/{item_id}`.
- Return an appropriate not-found response when an item ID does not exist.

### 🛠️ Validate and Test Requests

#### Description
Use Pydantic validation and FastAPI's interactive documentation to verify API behavior.

#### Requirements
Completed program should:

- Require valid data types and required fields for new and updated items.
- Return a validation error for an invalid request body.
- Test at least one successful request and one error response for each HTTP method.
- Demonstrate the API with example input and output.
