# Spec Check Skill

## Description
Validates that a proposed change matches the current spec and acceptance criteria.

## When to Use
Before any file write.

## Core Capability
Read @specs/… → compare with code diff → list violations or missing criteria.

## Success Criteria
100% spec coverage or clear justification for deviation.

## Usage Example
Apply spec-check to the proposed changes in backend/models.py against @specs/database/schema.md.