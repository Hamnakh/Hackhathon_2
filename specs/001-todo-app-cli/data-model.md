# Data Model: Todo Application CLI

## Task Entity

### Attributes
- **id** (integer, unique)
  - Auto-generated when a new task is created
  - Used as the primary identifier for operations
  - Sequential or UUID-based implementation

- **title** (string, required)
  - The main description of the task
  - Cannot be empty
  - Displayed in task lists

- **description** (string, optional)
  - Additional details about the task
  - Can be empty or null
  - Displayed in detailed views if available

- **completed** (boolean)
  - Indicates whether the task is completed or pending
  - Default value: False when creating a new task
  - Toggled between True and False

### Validation Rules
- Title must be provided (not empty)
- ID must be unique within the system
- ID must be an integer
- Completed status must be a boolean value

### State Transitions
- New Task: `completed = False` (default)
- Task Toggled: `completed = !completed` (switches to opposite state)

## Task Manager (Service Layer)

### Operations
- **Create Task**: Accepts title and optional description, returns Task with auto-generated ID
- **Read Task**: Accepts ID, returns Task object or None
- **Update Task**: Accepts ID and new values for title/description, returns updated Task
- **Delete Task**: Accepts ID, removes Task from storage
- **List Tasks**: Returns all Tasks in the system
- **Toggle Completion**: Accepts ID, changes the completed status of the Task