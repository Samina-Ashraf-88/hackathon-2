# Quickstart Guide: Phase I: In-Memory Python Console Todo Application

## Prerequisites
- Python 3.13+ installed
- UV package manager installed (for dependency management)

## Setup Instructions

1. Clone or create the project directory
2. Navigate to the project root
3. Install dependencies (if any) using UV:
   ```bash
   uv sync
   ```

   Or if starting fresh:
   ```bash
   uv init
   uv add <any-required-packages>
   ```

4. Run the application:
   ```bash
   python -m src.cli.main
   ```

## Running the Application

The application starts with a menu system that allows you to:

1. **Add Task**: Enter a title and optional description
2. **View Tasks**: See all tasks with their status (✔/✗)
3. **Update Task**: Modify an existing task by ID
4. **Delete Task**: Remove a task by ID
5. **Mark Complete/Incomplete**: Toggle task status by ID
6. **Exit**: Quit the application

## Basic Usage Flow

1. Launch the application
2. Select option 1 to add tasks with titles and descriptions
3. Use option 2 to view your task list
4. Practice updating, deleting, and toggling task status
5. Exit when finished (note: data is not persisted)

## Development Commands

- Run tests: `python -m pytest tests/`
- Format code: `black src/`
- Check types: `mypy src/`
- Lint code: `flake8 src/`

## Project Structure
```
src/
├── models/
│   └── task.py          # Task data model
├── services/
│   └── todo_service.py  # Business logic
└── cli/
    └── main.py          # Console interface
```

## Troubleshooting

- If you get import errors, ensure you're running from the project root
- If the application doesn't start, verify Python 3.13+ is installed
- All data is stored in memory only - tasks will be lost when the application exits