# GITutor Lesson 7 (Debugging): Fix Mutable Default Argument Bug

**Topic:** Functions & Parameters · **Difficulty:** Beginner · **Language:** Python 3  
**Learning Objective:** Avoid mutable default parameter bugs by defaulting to `None` and creating a fresh list per call.

---

## Your Task
Inspect and fix `src/record_log.py` where `def add_attempt(score, history=[]):` shares one list across independent function calls.
Use `history=None` and initialize a fresh list when `history is None`.

> **Rules:** Do not hard-code test outputs, and do not modify files in `tests/` or `.github/workflows/`.

---

## Repository Structure
- `src/record_log.py` — Buggy starter file to debug and fix.
- `tests/test_record_log.py` — Automated `pytest` checks (`test_independent_histories`, `test_appends_to_existing_history`).
- `pytest.ini` — Pytest configuration.
- `.github/workflows/gitutor-report-results.yml` — Runs `pytest` on push and reports verified results to GITutor.

---

## Step-by-Step Instructions

### 1. Prerequisites
- **Python 3.10+** and **Git** installed on your computer.
- Your **GitHub username** linked in your GITutor **Profile** (or via **Connect GitHub**) so automated results are attributed to your account.

### 2. Clone the Repository
```bash
git clone https://github.com/Zephyrdoestech/gitutor-ex-07-functions-debug.git
cd gitutor-ex-07-functions-debug
```

### 3. Fix the Bug
Open `src/record_log.py` in your editor and fix `add_attempt(score, history=None)`.

### 4. Run Automated Tests Locally
```bash
python -m pip install pytest
python -m pytest -v
```
Confirm all tests in `tests/test_record_log.py` pass before committing.

### 5. Commit & Push Your Work
```bash
git status
git add src/record_log.py
git commit -m "Complete Lesson 7 (debug)"
git push origin main
```

### 6. Verify Your Result in GITutor
1. Open the **Actions** tab in this repository on GitHub and confirm the **GITutor Exercise Grading** workflow passes.
2. Return to GITutor (**Roadmap**, **Lesson Workspace**, or **Learner Records**) to view your verified `PASSED` submission.
3. Both the **Coding** and **Debugging** exercises for Lesson 7 must pass to reach `100%` and unlock Lesson 8.

---

## Troubleshooting
- **`python` not recognized on Windows:** Try `py -m pip install pytest` and `py -m pytest -v`.
- **Results not showing in GITutor:** Verify your GitHub username in GITutor **Profile** matches the GitHub account that pushed the commit.
- **Tests fail on GitHub Actions after passing locally:** Make sure you did not edit `tests/` or `.github/workflows/` and that you committed and pushed `src/record_log.py`.
