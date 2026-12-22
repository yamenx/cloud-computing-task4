# Cloud Computing - Task 4: CI/CD with Git and Jenkins

A small Python calculator with unit tests, a Git repository, and a Jenkins
pipeline that clones the code, builds it and runs the tests.

## Language and framework: Python 3 + pytest

Why this choice:

- **Python 3 is already installed on almost every Jenkins Linux agent**, so the
  pipeline needs no compiler, no SDK download and no toolchain setup.
- **pytest writes JUnit XML natively** (`--junitxml=reports/junit.xml`), which is
  exactly the format Jenkins' `junit` step reads, so the test results show up on
  the build's Test Result page without any plugin juggling.
- **It exits with a non-zero code when a test fails**, so a red test turns the
  pipeline red automatically.
- Dependencies live in one `requirements.txt` and are installed into a local
  virtual environment, so the agent's system Python stays clean.

## Project structure

```
Jenkinsfile              the pipeline: clone -> build -> run unit tests
requirements.txt         test dependency (pytest)
src/calculator.py        the program (add, subtract, multiply, divide)
tests/test_calculator.py 9 unit tests
repo-link.txt            the Git repository URL (filled in after the push)
screenshots/             screenshots of the real pipeline run (see the note inside)
RUN_GUIDE.md             step-by-step guide to run it on Jenkins
```

## The program

`src/calculator.py` exposes four functions: `add`, `subtract`, `multiply` and
`divide`. `divide` raises `CalculatorError` when the divisor is zero. The tests
cover normal cases, negative numbers, a float result, multiplying by zero and
the divide-by-zero error.

## Run the tests locally

```
python3 -m venv .venv
.venv/bin/pip install -r requirements.txt
.venv/bin/python -m pytest -v
```

On Windows (PowerShell):

```
python -m venv .venv
.venv\Scripts\pip install -r requirements.txt
.venv\Scripts\python -m pytest -v
```

Expected result: `9 passed`.

## Point Jenkins at the repository

1. Push this project to a GitHub repository (public, so it is accessible).
2. In Jenkins: **New Item** -> name it -> **Pipeline** -> OK.
3. Under **Pipeline**: Definition = **Pipeline script from SCM**,
   SCM = **Git**, Repository URL = your repo URL, Branch = `*/main`,
   Script Path = `Jenkinsfile`.
4. **Save**, then **Build Now**.

The job must be created as *Pipeline script from SCM* (not "Pipeline script"),
because the first stage uses `checkout scm` to clone the repository.

## The pipeline stages

| Stage | What it does |
| --- | --- |
| Clone / Pull Repository | `checkout scm` clones the repo and prints the last commit |
| Build Project | creates a virtual environment, installs `requirements.txt`, byte-compiles `src/` |
| Run Unit Tests | runs pytest and writes `reports/junit.xml` |

After the run, the `post` block publishes `reports/junit.xml` with the `junit`
step, which is what fills the build's **Test Result** page.
