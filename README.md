# In-Memory Python Console Todo Application

A command-line todo application that stores tasks in memory with no persistence, built with Python 3.13+.

## Features

- Add tasks with title and optional description
- View all tasks with completion status
- Update task details
- Delete tasks
- Mark tasks as complete/incomplete
- Console-based user interface

## Prerequisites

- Python 3.13+
- UV package manager (optional, for dependency management)

## Setup

1. Clone or download the repository
2. Navigate to the project directory
3. Install dependencies (if any) using UV:
   ```bash
   uv sync
   ```

   Or if starting fresh:
   ```bash
   uv init
   ```

## Usage

Run the application using Python:

```bash
python -m src.cli.main
```

## Application Workflow

1. Launch the application
2. Select from the main menu:
   - 1: Add Task - Create a new task with title and optional description
   - 2: View All Tasks - Display all tasks with their status
   - 3: Update Task - Modify an existing task's title or description
   - 4: Delete Task - Remove a task by ID
   - 5: Mark Task Complete/Incomplete - Toggle a task's completion status
   - 6: Exit - Quit the application

## Project Structure

```
src/
├── models/
│   └── task.py          # Task data model and TaskList collection
├── services/
│   └── todo_service.py  # Business logic for CRUD operations
└── cli/
    └── main.py          # Main console interface and menu system

tests/
├── unit/
│   ├── test_task.py     # Unit tests for Task model
│   └── test_todo_service.py  # Unit tests for todo service
└── integration/
    └── test_cli_flow.py # Integration tests for CLI interactions
```

## Development

### Running Tests

Unit tests:
```bash
python -m pytest tests/unit/
```

Integration tests:
```bash
python -m pytest tests/integration/
```

All tests:
```bash
python -m pytest tests/
```

### Architecture

The application follows a clean architecture pattern:

- **Models** (src/models/): Data structures and business entities
- **Services** (src/services/): Business logic and operations
- **CLI** (src/cli/): User interface and input handling

## Limitations

- Data is stored only in memory and will be lost when the application exits
- Single-user application with no concurrency handling
- No data persistence beyond application runtime