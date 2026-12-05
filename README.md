<<<<<<< HEAD

# Conda & JupyterLab Setup — Reproducible Data Pipeline

A GitHub-ready starter project for **Day 1, Task 1: Conda & Jupyter Notebook setup**.

This repository demonstrates how to create an isolated Conda environment, register it as a Jupyter kernel, launch JupyterLab, and run a small, reproducible data-processing pipeline.

## What you will build

1. A dedicated Conda environment named `data-pipeline`.
2. A JupyterLab workspace with a project-specific Python kernel.
3. A small CSV-to-cleaned-CSV workflow using pandas.
4. Basic input validation, logging, tests, and a command-line entry point.
5. A repeatable setup that can be shared with teammates through `environment.yml`.

## Technology stack

| Technology | Purpose |
|---|---|
| Miniconda / Anaconda | Environment and package management |
| Python 3.11 | Main programming language |
| JupyterLab | Interactive notebook environment |
| ipykernel | Makes the Conda environment selectable inside Jupyter |
| pandas | Tabular data loading and transformation |
| NumPy | Numerical operations and missing-value handling |
| Matplotlib / Seaborn | Data visualization |
| scikit-learn | Common machine-learning utilities for later tasks |
| pytest | Automated tests |
| Ruff | Python linting and formatting |

## Repository structure

```text
conda-jupyter-data-pipeline/
├── .github/workflows/tests.yml
├── data/
│   ├── raw/sample_sales.csv
│   └── processed/.gitkeep
├── notebooks/
│   └── 01_environment_and_data_pipeline.ipynb
├── outputs/.gitkeep
├── src/data_pipeline/
│   ├── __init__.py
│   ├── pipeline.py
│   └── cli.py
├── tests/test_pipeline.py
├── .gitignore
├── .python-version
├── environment.yml
├── LICENSE
├── Makefile
└── README.md
```

## 1. Install Conda

Choose one distribution:

- **Miniconda** (lightweight): https://docs.conda.io/projects/miniconda/en/latest/
- **Anaconda Distribution** (includes a larger collection of tools): https://www.anaconda.com/download

After installation, open **Anaconda Prompt** on Windows, or a terminal on macOS/Linux, and verify:

```bash
conda --version
```

If the command is not found, reopen the terminal or complete the Conda installation/PATH setup for your operating system.

## 2. Get the project

Download the ZIP from this task, extract it, and open a terminal in the extracted project directory. If you clone it after uploading to GitHub:

```bash
git clone https://github.com/<your-username>/conda-jupyter-data-pipeline.git
cd conda-jupyter-data-pipeline
```

## 3. Create the environment

```bash
conda env create -f environment.yml
conda activate data-pipeline
```

If you change dependencies later, update the environment:

```bash
conda env update -f environment.yml --prune
```

Verify the active interpreter:

```bash
python --version
python -c "import pandas, numpy, jupyterlab; print('Environment OK')"
```

## 4. Register and launch JupyterLab

```bash
python -m ipykernel install --user --name data-pipeline --display-name "Python (data-pipeline)"
jupyter lab
```

In JupyterLab, open `notebooks/01_environment_and_data_pipeline.ipynb`. Use **Kernel → Change Kernel → Python (data-pipeline)** if it is not already selected.

To stop JupyterLab, focus the terminal and press `Ctrl+C`, then confirm if prompted.

## 5. Run the pipeline without a notebook

From the repository root, with the environment activated:

```bash
python -m data_pipeline.cli --input data/raw/sample_sales.csv --output data/processed/clean_sales.csv
```

The command prints a summary and writes a cleaned CSV. The `src` directory is added to the Python path by the notebook; for the CLI, install the project in editable mode once:

```bash
python -m pip install -e .
```

This project includes a minimal `pyproject.toml` for that purpose.

## 6. Run tests and code quality checks

```bash
pytest -q
ruff check .
ruff format --check .
```

Format code automatically when needed:

```bash
ruff format .
```

## 7. Expected output

The sample dataset includes a few intentionally messy values (whitespace and one missing quantity). The pipeline:

- validates required columns;
- trims text fields;
- converts numeric columns safely;
- removes rows missing required values;
- creates `revenue = quantity * unit_price`;
- writes a cleaned CSV and returns a compact summary.

You should see a processed file at `data/processed/clean_sales.csv`.

## Environment management cheatsheet

```bash
conda env list
conda info --envs
conda activate data-pipeline
conda deactivate
conda env remove --name data-pipeline
```

## Troubleshooting

**`conda` is not recognized (Windows):** Open Anaconda Prompt / Miniconda Prompt first. Avoid manually editing PATH unless you understand the installation configuration.

**Jupyter does not show the project kernel:** Activate `data-pipeline`, run the `ipykernel install` command again, then restart JupyterLab.

**Wrong Python is running:** In a notebook cell, run:

```python
import sys
print(sys.executable)
```

The path should point to the `data-pipeline` environment.

**Package import fails in the notebook:** Confirm you opened JupyterLab from the repository root and ran `python -m pip install -e .` inside the activated environment.

**Port 8888 is busy:** JupyterLab usually offers another available port in the terminal output.

## Reproducibility note

`environment.yml` records the direct dependencies needed by this exercise. Conda may resolve slightly different compatible transitive versions over time. For strict team/production reproducibility, generate and review a platform-specific lock file (for example with `conda-lock`) and pin deployment dependencies after testing.

## Learning outcomes

By completing this task, you should be able to explain virtual environments, dependency isolation, Conda environment files, Jupyter kernels, notebooks versus Python modules, data validation, and a simple repeatable data pipeline.

## License

MIT — see [LICENSE](LICENSE).
=======
# conda-jupyter-data-pipeline
The main objective is to set up a professional Python development environment using Conda and JupyterLab.  In data science and AI/ML development, we frequently work with different Python libraries, such as NumPy, Pandas, Scikit-learn and Matplotlib.  Managing all these dependencies in one global Python environment can create conflicts.
>>>>>>> 0f4dde630ae391b0a49f01fdb906453595747a08
