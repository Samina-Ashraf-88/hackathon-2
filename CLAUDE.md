# Claude Code Instructions for Todo Application

This document provides instructions for using Claude Code with the In-Memory Python Console Todo Application.

## Project Overview

The Todo Application is a command-line application that allows users to manage tasks in memory. It implements basic CRUD operations for tasks with a console-based interface.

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

## Working with the Code

### Adding New Features

When adding new features, follow the existing architecture pattern:

1. **Models**: Add new data structures to the models directory
2. **Services**: Add new business logic to the services directory
3. **CLI**: Add new user interface elements to the CLI directory

### Running the Application

To run the application:
```bash
python -m src.cli.main
```

### Running Tests

To run unit tests:
```bash
python -m pytest tests/unit/
```

To run integration tests:
```bash
python -m pytest tests/integration/
```

To run all tests:
```bash
python -m pytest tests/
```

## Code Standards

- Follow PEP 8 style guidelines
- Include docstrings for all public methods and classes
- Write unit tests for new functionality
- Maintain separation of concerns between models, services, and CLI layers
- Use type hints for function parameters and return values

## Common Tasks for Claude Code

### Adding a New Feature

1. Update the specification if needed
2. Add new methods to the appropriate service class
3. Add corresponding model changes if needed
4. Add CLI handlers to interact with the new functionality
5. Write unit tests for the new functionality
6. Update documentation as needed

### Modifying Existing Functionality

1. Review the existing implementation in the appropriate layer (model, service, or CLI)
2. Update the implementation while maintaining backward compatibility where possible
3. Update unit tests to reflect the changes
4. Run all tests to ensure nothing is broken

### Adding Error Handling

1. Add validation at the appropriate layer (usually in services)
2. Add error messages in the CLI layer for user feedback
3. Write tests to ensure error conditions are handled properly