# Weather API Service Stub Module

A type-safe, decoupled mock Weather API Service built from scratch using strict Test-Driven Development (TDD) methodologies.

## 🛠️ Architecture & Design Decisions

This module follows clean code methodologies and **SOLID** principles:
- **Dependency Inversion Principle (DIP):** `WeatherService` does not depend on a concrete dataset. Instead, it depends entirely on the abstract base class interface `WeatherProvider`.
- **Single Responsibility Principle (SRP):** Data storage/mock ingestion is handled entirely by the Provider, error hierarchies live inside `exceptions.py`, data models utilize immutable dataclasses, and request routing is governed by the core `WeatherService`.
- **Type Safety:** The entire codebase enforces strict type-hint compliance, passing `mypy --strict` flawlessly.

## 🧪 TDD Development Lifecycle

Development followed the rigid **Red-Green-Refactor** development cycle:
1. **Red:** Wrote isolated test validation cases inside `tests/test_service.py` before core feature blocks or structural modules were declared.
2. **Green:** Implemented the absolute minimal execution blocks to satisfy existing assertions and transition tests into a passing state.
3. **Refactor:** Cleaned up implementation mechanics, structured type annotations, and integrated standard python logging modules safely without breaking code flows.

## 🚀 Environment Verification & Testing

### Running Tests and Coverage Execution
```bash
# Run full pytest suite
python -m pytest

# Execute coverage engine report
coverage run -m pytest
coverage report -m
