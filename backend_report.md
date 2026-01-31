# FastAPI Backend for BrainFog AI Assistant

This document provides a comprehensive overview of the FastAPI backend developed for the BrainFog AI personal assistant. The backend is designed to handle memory storage, retrieval, and AI-powered queries, providing a solid foundation for the BrainFog application.

## Project Overview

The backend is built with Python and FastAPI, utilizing a SQLite database for local-first data storage. It is structured as a modular and scalable application, with clear separation of concerns between different components. The core features include:

- **RESTful API**: A comprehensive set of API endpoints for managing memories and interacting with the AI assistant.
- **Database Integration**: SQLAlchemy ORM for database interactions with a SQLite backend.
- **AI Integration**: Integration with OpenAI's language models for natural language understanding and generation.
- **Modular Architecture**: A clean and organized project structure that separates concerns into distinct modules for configuration, database, models, repositories, services, and API endpoints.

## Project Structure

The backend project is organized into the following directory structure:

```
/brainfog-server
├── app/
│   ├── agents/         # Multi-agent system for memory operations
│   ├── config/         # Configuration management
│   ├── database/       # Database models and setup
│   ├── models/         # Data models and embedding models
│   ├── repositories/   # Data access layer
│   ├── services/       # Business logic services
│   └── schemas/        # Pydantic schemas for API validation
├── tests/              # Unit and integration tests
├── .env.example        # Example environment variables
├── main.py             # FastAPI application entry point
└── requirements.txt    # Python dependencies
```

## API Endpoints

The following table summarizes the available API endpoints:

| Method | Endpoint                 | Description                                      |
|--------|--------------------------|--------------------------------------------------|
| POST   | `/api/memory`            | Create a new memory.                             |
| GET    | `/api/memory`            | List all memories with pagination.               |
| GET    | `/api/memory/{memory_id}`| Get a specific memory by ID.                     |
| PUT    | `/api/memory/{memory_id}`| Update an existing memory.                       |
| DELETE | `/api/memory/{memory_id}`| Delete a memory.                                 |
| POST   | `/api/search`            | Search memories by keywords or text content.     |
| GET    | `/api/search`            | Search memories by query string.                 |
| POST   | `/api/query`             | Send a query to the AI assistant.                |
| GET    | `/health`                | Health check endpoint.                           |
| GET    | `/`                      | Root endpoint with API information.              |

## Getting Started

To run the backend server, follow these steps:

1.  **Install Dependencies**: Navigate to the `brainfog-server` directory and install the required Python packages:

    ```bash
    cd brainfog-server
    pip install -r requirements.txt
    ```

2.  **Configure Environment**: Create a `.env` file from the example and add your OpenAI API key:

    ```bash
    cp .env.example .env
    # Edit .env and add your OPENAI_API_KEY
    ```

3.  **Run the Server**: Start the FastAPI server using Uvicorn:

    ```bash
    python -m uvicorn main:app --reload
    ```

The API documentation will be available at `http://localhost:8000/docs`.

## Conclusion

This FastAPI backend provides a robust and scalable foundation for the BrainFog AI personal assistant. The modular design allows for easy extension and maintenance, and the comprehensive API provides all the necessary functionality for building a rich user experience. The full source code is provided in the attached archive for your reference.
