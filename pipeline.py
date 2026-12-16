import ast, os, sys
from pathlib import Path
import nbformat
from nbclient import NotebookClient

ROOT = Path(__file__).resolve().parent
os.chdir(ROOT)
nb = nbformat.read(ROOT / "TheMentalist.ipynb", as_version=4)
nbformat.validate(nb)
for cell in nb.cells:
    if cell.cell_type == "code":
        source = cell.source
        if source.startswith("%%writefile "):
            source = source.split("\n", 1)[1]
        ast.parse(source)
print("Notebook structure and Python syntax validated")
if "--check" not in sys.argv:
    os.environ.setdefault("DATASET_DIR", str(ROOT / "dataset_ml"))
    os.environ.setdefault("MPLBACKEND", "Agg")
    Path("artifacts").mkdir(exist_ok=True)
    try:
        NotebookClient(nb, timeout=14400, kernel_name="python3").execute()
    finally:
        nbformat.write(nb, "artifacts/executed.ipynb")
    assert len(list(Path("deployment/models").glob("*.joblib"))) == 5
    print("Training and notebook acceptance tests completed")
