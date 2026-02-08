# DB Migration Skill

## Description
Generates / reviews SQLModel → Alembic migration when schema changes.

## When to Use
specs/database/schema.md updated.

## Core Capability
Diff old vs new model → suggest migration script.

## Success Criteria
Migration applies without errors, schema matches spec.

## Usage Example
Apply db-migration to add due_date field to tasks table.