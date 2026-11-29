# Contributing to AskHR

## Before contributing
- Read AGENTS.md and SKILLS.md.
- Read docs/security.md.
- Use synthetic data only.
- Inspect existing implementation before modifying it.

## Development setup
```powershell
py -3.11 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -e ".[dev]"
```

## Quality checks
```powershell
ruff check .
pytest
```

## Pull requests
Include problem, implementation, tests, security implications, documentation updates, and known limitations.

Never claim tests passed unless they were executed successfully.
