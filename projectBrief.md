# Project Brief: MedGemma Document Analysis Application

This document outlines the proposed technical stack and architecture for a web application that allows users to upload documents, have them analyzed by a local MedGemma model via Ollama, and view the results.

The architecture is designed to be simple for the initial implementation while allowing for easy integration with MinIO for object storage in the future.

## Project Goal

* Provide clinical decision support for imaging

## Key Features

* File Upload: Users can upload documents through a web interface.
* AI Analysis: Uploaded documents are processed by a locally running MedGemma model using Ollama.
* Result Display: The analysis from the MedGemma model is displayed to the user on the screen.

## Overall Architecture

* Backend Structure:
  - Use FastAPI APIRouter patterns for modular routing
  - Implement proper separation of concerns with controllers and services layers
  - Organize API endpoints following RESTful principles
  - Use dependency injection for better testability and maintainability

* Frontend Structure:
  - Implement best practice React application structure
  - Organize components in a hierarchical folder structure
  - Use context API or Redux for state management
  - Follow industry standards for file organization and naming conventions
  - Implement scalable folder architecture for maintainability and code reusability

## Proposed Tech Stack

### Frontend
* React: A popular and robust JavaScript library for building user interfaces. It has a large ecosystem of libraries and tools that will make it easy to build the file upload and result display features.
* Tailwind CSS: A utility-first CSS framework that will allow us to quickly build a modern and responsive user interface.

### Backend
* Python: A versatile and widely-used language, especially in the AI/ML space.
* FastAPI: A modern, fast (high-performance) web framework for building APIs with Python. It's easy to learn and use, and it has automatic interactive documentation.
* Uvicorn: A lightning-fast ASGI server to run our FastAPI application.

### AI Model
* Ollama: To serve the MedGemma model locally.
* MedGemma: The specific model for medical document analysis.

## Development Phases

### Phase 1: Local Development
#### Setup:
* Set up a new React project.
* Set up a new FastAPI project.
* Install and run Ollama with the MedGemma model.

#### Backend:
* Create an API endpoint to handle file uploads.
* Save the uploaded file to a local directory.
* Create a service to communicate with the Ollama API.
* Create an API endpoint to process the file with Ollama and return the result.

#### Frontend:
* Create a file upload component.
* Create a component to display the results from the backend.
* Connect the frontend to the backend API.

### Phase 2: MinIO Integration
#### Setup:
* Install and run a local MinIO server.
* Create a bucket in MinIO for our application.

#### Backend:
* Add the MinIO client library to our FastAPI project.
* Update the file upload logic to upload the file to our MinIO bucket instead of the local filesystem.
* Update the Ollama processing logic to use the file from MinIO.