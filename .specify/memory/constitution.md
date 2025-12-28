<!--
Sync Impact Report:
Version change: N/A → 1.0.0
Added sections: Spec-Driven Development, Code Generation Only, CLI Interface, Test-First, In-Memory Storage, Phase I Scope
Removed sections: None
Modified sections: None
Templates requiring updates: ✅ .specify/templates/plan-template.md, ✅ .specify/templates/spec-template.md, ✅ .specify/templates/tasks-template.md, ✅ .qwen/commands/sp.plan.toml
Follow-up TODOs: None
-->
# Todo App Constitution

## Core Principles

### Spec-Driven Development
All behavior must be derived from written specifications; Implementation follows formal specs exclusively, no ad-hoc development

### Code Generation Only
Code implementation MUST be generated using Claude Code; No manual code writing by developers; Strict automation-first approach

### CLI Interface
Command Line Interface required; Text I/O protocol: stdin/args → stdout, errors → stderr; Human-readable output

### Test-First (NON-NEGOTIABLE)
TDD mandatory: Specifications written → Approved → Tests fail → Then implement; Red-Green-Refactor cycle strictly enforced

### In-Memory Storage
Storage limited to in-memory only (no files, no database); Tasks exist only during runtime; No persistence after program exit

### Phase I Scope
Only implement Add, View, Update, Delete, Complete/Incomplete tasks; No advanced, web, AI, or database features in Phase I

## Technology Constraints

Language: Python 3.13+; Environment: UV; Architecture: Clean, modular Python code; Separation of concerns (models, services, UI)

## Development Workflow

Feature specifications must precede implementation; All changes require spec alignment; Clean, readable and maintainable code structure required

## Governance
Constitution supersedes all other practices; Amendments require specification documentation; All implementations must verify compliance with these principles

**Version**: 1.0.0 | **Ratified**: 2025-12-20 | **Last Amended**: 2025-12-20
