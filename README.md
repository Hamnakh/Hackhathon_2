# Todo Application CLI

A console-based Todo application that operates entirely in memory. The application allows users to add, view, update, delete, and mark tasks as complete/incomplete.

## Features

- Add tasks with title and optional description
- View all tasks with their completion status
- Update existing tasks
- Delete tasks
- Mark tasks as complete or incomplete
- All data stored in-memory only (no persistence after exit)

## Technology Stack

- Python 3.13+
- Standard library only (no external dependencies beyond testing)

## Project Structure

```
src/
├── models/
│   └── task.py          # Task model definition
├── services/
│   └── task_manager.py  # Task management service
└── cli/
    └── main.py          # CLI interface and main application entry point

tests/
├── unit/
│   ├── models/
│   └── services/
└── integration/
    └── cli/
```

## Installation and Setup

1. Clone the repository
2. Make sure you have Python 3.13+ installed
3. Install dependencies (if any) using `uv pip install -e .`

## Running the Application

To start the application:

```
python src/cli/main.py
```

 python -m src.cli.main

## Running Tests

To run the unit tests:

```
pytest tests/unit
```

To run the integration tests:

```
pytest tests/integration
```

To run all tests:

```
pytest
```

## Architecture

The application follows a clean architecture pattern with separation of concerns:

- **Models**: Define the data structures (Task model)
- **Services**: Handle business logic (TaskManager service)
- **CLI**: Handle user interface and interaction

## License

MIT License