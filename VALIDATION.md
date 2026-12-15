## Verification

Run `python scripts/validate_course.py` after cloning. This checks the 60 notebook pairs and their reading files and Python syntax; it does not execute code. Install `jupyter nbconvert ipykernel` and execute solved notebooks with `jupyter nbconvert --to notebook --execute --output-dir /tmp/course-outputs solutions/day-01.ipynb` (repeat for all days). Colab execution, Docker integration and cloud deployment remain unverified. No AWS resources are created by the notebooks.
