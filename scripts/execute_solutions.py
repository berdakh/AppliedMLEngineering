from pathlib import Path
import nbformat
from nbclient import NotebookClient

root=Path(__file__).resolve().parents[1]
for path in sorted((root/"solutions").glob("day-*.ipynb")):
    notebook=nbformat.read(path,as_version=4)
    nbformat.validate(notebook)
    NotebookClient(notebook,timeout=60,kernel_name="python3").execute()
    print("PASS",path.name,flush=True)
