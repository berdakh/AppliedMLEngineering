# Validation status

The previous course validation workflow succeeded on the core API and original solved notebooks. This revision adds eight conceptual handbook chapters, 60 website lesson pages, setup and troubleshooting guides, and expanded Days 1–7 readings and student/solution notebooks with automatic checks. Days 8–60 still use their original compact companion exercises. Updated CI is required before claiming the revised notebooks execute successfully.

Run python scripts/validate_course.py, install machineguard/requirements-dev.txt, run pytest inside machineguard, and run python scripts/execute_solutions.py. No actual AWS provisioning. Docker runtime and real-data training have not been verified in this publishing session. Student notebooks intentionally contain unfinished exercise cells; solved notebooks are the execution target.

The visual atlas contains 60 original SVG diagrams and 60 scenario/reference companions. References and visual rendering require further independent verification. Scenarios are hypothetical teaching examples, not documented deployments. The atlas is linked from the daily lesson index; it has not been embedded in every notebook.

The 60 three-hour study plans and 13-resource public project library have been authored and published. External resources were located by web search; their code has not been executed. The plans include learner extensions beyond the implemented core and must not be counted as completed integration labs. Website and notebook rendering require verification.
