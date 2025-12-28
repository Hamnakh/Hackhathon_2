# Quickstart Guide: Todo Application CLI

## Prerequisites
- Python 3.13+ installed on your system
- UV package manager (as specified in constitution)

## Setup Instructions

1. Clone or navigate to the project directory:
   ```bash
   cd /path/to/todo-app
   ```

2. Install dependencies using UV:
   ```bash
   uv sync
   # or if starting fresh
   uv venv
   uv pip install -r requirements.txt
   ```

## Running the Application

To start the Todo application:
```bash
cd src/cli
python main.py
```

## Basic Usage

Once the application starts, you'll see a menu with options:
1. Add Task
2. View Task List
3. Update Task
4. Delete Task
5. Mark Task as Complete/Incomplete
6. Exit

### Example Workflow

1. **Add a task**:
   - Select option 1
   - Enter a title for your task
   - Optionally enter a description
   - The system will assign a unique ID and mark it as incomplete

2. **View tasks**:
   - Select option 2
   - All tasks will be displayed with their ID, title, and completion status

3. **Mark task as complete**:
   - Select option 5
   - Enter the ID of the task you want to mark as complete
   - The system will toggle the completion status

## Development

When modifying the application:
- Models are in `src/models/`
- Business logic is in `src/services/`
- CLI interface is in `src/cli/`
- Tests are in `tests/`

## Testing

To run the tests:
```bash
pytest
```

## Notes

- All data is stored in memory only and will be lost when the application exits
- Task IDs are auto-generated as unique integers
- The application is designed for single-user use