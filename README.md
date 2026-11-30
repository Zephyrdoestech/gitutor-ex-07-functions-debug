# GITutor Lesson 7 (Debugging): Fix Mutable Default Argument Bug

## Task
Fix `src/record_log.py` where `def add_attempt(score, history=[]):` shares one list across independent function calls.
Use `history=None` and initialize a fresh list when `history is None`.

## Run Tests Locally
```bash
python -m pip install pytest
python -m pytest -q
```
