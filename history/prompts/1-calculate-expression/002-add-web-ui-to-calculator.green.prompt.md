---
id: 002
title: Add Web UI to Calculator
stage: green
date: 2025-12-03
surface: agent
model: Gemini
feature: 1-calculate-expression
branch: 001-calculate-expression
user: user
command: add UI in the project
labels: ["ui", "flask", "web"]
links:
  spec: null
  ticket: null
  adr: null
  pr: null
files:
 - pyproject.toml
 - templates/index.html
 - main.py
 - README.md
 - specs/001-calculate-expression/tasks.md
tests:
 - "none"
---

## Prompt

add UI in the project

## Response snapshot

I have added a web-based user interface to the calculator project using Flask.

- Added `flask` as a dependency.
- Created an HTML template for the UI.
- Created a `main.py` to run the Flask application.
- Updated the `README.md` with instructions on how to run the web UI.
- Updated `tasks.md` to reflect the new UI feature.

You can now run the web UI with the command `flask run`.

## Outcome

- ✅ Impact: Added a user-friendly web interface to the calculator.
- 🧪 Tests: n/a
- 📁 Files: 5 files modified/created.
- 🔁 Next prompts: The project can be further extended with more features.
- 🧠 Reflection: Successfully added a UI to the project, demonstrating the ability to extend functionality.

## Evaluation notes (flywheel)

- Failure modes observed: none
- Graders run and results (PASS/FAIL): PASS
- Prompt variant (if applicable): null
- Next experiment (smallest change to try): n/a
