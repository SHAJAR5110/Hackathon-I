# UV Package Manager - Advanced Guide

## Complete UV Workflow

### Project Initialization
```bash
# Create new project
uv init my-ai-project
cd my-ai-project

# Initialize with specific Python version
uv init my-project --python 3.11

# Pin Python version
uv python pin 3.11.7

# Check available Python versions
uv python list
```

### Dependency Management

```bash
# Add dependencies
uv add torch torchvision torchaudio
uv add transformers datasets
uv add pandas numpy scikit-learn

# Add with version constraints
uv add "numpy>=1.24,<2.0"
uv add "torch==2.1.0"

# Add from PyPI with extras
uv add "langchain[openai]"

# Add from git
uv add "git+https://github.com/openai/whisper.git"
uv add "git+https://github.com/org/repo.git@branch-name"
uv add "git+https://github.com/org/repo.git@v1.0.0"  # Specific tag

# Add from local path
uv add ./path/to/local/package

# Add development dependencies
uv add --dev pytest pytest-cov
uv add --dev ruff mypy black isort
uv add --dev jupyter ipython

# Add optional dependencies (groups)
uv add --group docs sphinx sphinx-rtd-theme
uv add --group viz plotly matplotlib seaborn

# Remove dependencies
uv remove package-name
uv remove --dev pytest

# Update dependencies
uv sync --upgrade  # Update all
uv upgrade package-name  # Update specific package

# Install from lock file (CI/CD)
uv sync  # Reproducible install

# Install without dev dependencies
uv sync --no-dev
```

### Virtual Environment Management

```bash
# Create virtual environment
uv venv

# Create with specific Python version
uv venv --python 3.11

# Create with custom name
uv venv .venv-cuda

# Activate (Linux/Mac)
source .venv/bin/activate

# Activate (Windows)
.venv\Scripts\activate

# Deactivate
deactivate

# Remove virtual environment
rm -rf .venv
```

### Running Commands

```bash
# Run script with project environment
uv run python train.py
uv run python -m src.main

# Run with additional dependencies (temporary)
uv run --with pandas --with matplotlib python analyze.py

# Run pytest
uv run pytest tests/

# Run with environment variables
ENV_VAR=value uv run python script.py

# Run Jupyter
uv run jupyter lab

# Run with specific Python version
uv run --python 3.11 python script.py
```

## Advanced Features

### Workspaces & Monorepos

```toml
# Root pyproject.toml
[tool.uv.workspace]
members = ["packages/*"]

# packages/ml-models/pyproject.toml
[project]
name = "ml-models"
version = "0.1.0"

# packages/data-processing/pyproject.toml
[project]
name = "data-processing"
version = "0.1.0"
dependencies = ["ml-models"]  # Internal dependency

# Install all workspace packages
uv sync

# Add dependency to workspace member
cd packages/ml-models
uv add torch
```

### Lock File Management

```bash
# Update lock file
uv lock

# Upgrade lock file
uv lock --upgrade

# Check lock file status
uv lock --check

# Export to requirements.txt
uv export --format requirements-txt > requirements.txt

# Export with hashes
uv export --format requirements-txt --hash > requirements.txt
```

### Platform-Specific Dependencies

```toml
[project.dependencies]
torch = [
    {version = ">=2.0.0", markers = "sys_platform == 'linux'"},
    {version = ">=2.0.0", markers = "sys_platform == 'darwin'"},
]

# CUDA-specific
[tool.uv]
index-url = "https://download.pytorch.org/whl/cu118"  # PyTorch with CUDA 11.8
```

### Private Package Repositories

```toml
# pyproject.toml
[tool.uv]
index-url = "https://pypi.org/simple"

[[tool.uv.index]]
url = "https://your-private-repo.com/simple"
name = "private"

# Use token authentication
[[tool.uv.index]]
url = "https://__token__:${PRIVATE_REPO_TOKEN}@your-repo.com/simple"
name = "private-auth"
```

```bash
# Set token in environment
export PRIVATE_REPO_TOKEN="your-token-here"

# Install with private repo
uv sync
```

## Migration from Other Tools

### From pip/requirements.txt

```bash
# Convert requirements.txt to pyproject.toml
uv add $(cat requirements.txt | grep -v "^#" | tr '\n' ' ')

# Or manually create pyproject.toml
cat > pyproject.toml << 'EOF'
[project]
name = "my-project"
version = "0.1.0"
requires-python = ">=3.11"
dependencies = [
    # Copy from requirements.txt
]
EOF

# Then sync
uv sync
```

### From Poetry

```bash
# UV can read poetry.lock
uv sync

# Convert pyproject.toml format
# Most Poetry configs work with UV

# Update dependency format if needed
[tool.poetry.dependencies]  # Remove this section
python = "^3.11"

# Becomes
[project]
requires-python = ">=3.11"
dependencies = ["package>=1.0"]
```

### From Conda

```bash
# Export conda environment
conda list --export > conda-packages.txt

# Install equivalents with UV
uv init
uv add $(cat conda-packages.txt | awk '{print $1"=="$2}')

# Some conda packages may need different names
# numpy-base -> numpy
# pytorch-cuda -> torch with CUDA index
```

## Best Practices

### Project Structure with UV

```
my-ai-project/
├── .python-version          # Python version (3.11.7)
├── pyproject.toml           # Project config & dependencies
├── uv.lock                  # Lock file (commit to git)
├── .venv/                   # Virtual environment (gitignore)
├── README.md
├── .gitignore
├── .env.example
├── src/
│   ├── __init__.py
│   └── main.py
├── tests/
│   └── test_main.py
├── scripts/
│   └── train.py
└── notebooks/
    └── analysis.ipynb
```

### pyproject.toml Best Practices

```toml
[project]
name = "my-ai-project"
version = "0.1.0"
description = "AI project with PyTorch"
readme = "README.md"
requires-python = ">=3.11"
license = {text = "MIT"}
authors = [
    {name = "Your Name", email = "you@example.com"}
]

# Core dependencies
dependencies = [
    "torch>=2.1.0",
    "numpy>=1.24.0,<2.0",
    "pandas>=2.0.0",
]

# Optional dependency groups
[project.optional-dependencies]
dev = [
    "pytest>=7.4.0",
    "pytest-cov>=4.1.0",
    "ruff>=0.1.0",
    "mypy>=1.7.0",
]
docs = [
    "sphinx>=7.0.0",
    "sphinx-rtd-theme>=1.3.0",
]
viz = [
    "matplotlib>=3.7.0",
    "seaborn>=0.12.0",
]

# UV-specific configuration
[tool.uv]
# Use specific Python version
python-version = "3.11"

# Package indexes
index-url = "https://pypi.org/simple"

# Additional indexes for PyTorch with CUDA
[[tool.uv.index]]
url = "https://download.pytorch.org/whl/cu118"
name = "pytorch-cuda"

# Code quality tools
[tool.ruff]
line-length = 100
target-version = "py311"

[tool.mypy]
python_version = "3.11"
strict = true

[tool.pytest.ini_options]
testpaths = ["tests"]
addopts = "-v --cov=src"
```

### .gitignore for UV Projects

```gitignore
# Python
__pycache__/
*.py[cod]
*$py.class
*.so
.Python

# Virtual environments
.venv/
venv/
ENV/
env/

# UV cache (optional - can commit)
.uv/

# IDE
.vscode/
.idea/
*.swp
*.swo

# Data & Models (large files)
data/
models/
*.pth
*.ckpt
*.h5

# Jupyter
.ipynb_checkpoints/
*.ipynb

# Environment variables
.env
.env.local

# OS
.DS_Store
Thumbs.db

# Distribution
dist/
build/
*.egg-info/
```

## Performance Optimization

### Parallel Downloads
```bash
# UV downloads packages in parallel by default
# Adjust concurrency if needed
UV_CONCURRENT_DOWNLOADS=10 uv sync
```

### Cache Management
```bash
# Clear UV cache
uv cache clean

# Check cache size
uv cache dir
du -sh $(uv cache dir)

# Clean specific package
uv cache clean torch
```

### Offline Mode
```bash
# Download dependencies for offline use
uv sync --offline

# Use only cached packages
UV_NO_NETWORK=1 uv sync
```

## CI/CD Integration

### GitHub Actions
```yaml
name: CI

on: [push, pull_request]

jobs:
  test:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v3
      
      - name: Set up Python
        uses: actions/setup-python@v4
        with:
          python-version: '3.11'
      
      - name: Install UV
        run: curl -LsSf https://astral.sh/uv/install.sh | sh
      
      - name: Install dependencies
        run: uv sync
      
      - name: Run tests
        run: uv run pytest
      
      - name: Run linter
        run: uv run ruff check .
      
      - name: Type check
        run: uv run mypy src/
```

### Docker
```dockerfile
FROM python:3.11-slim

# Install UV
RUN curl -LsSf https://astral.sh/uv/install.sh | sh
ENV PATH="/root/.cargo/bin:$PATH"

WORKDIR /app

# Copy dependency files
COPY pyproject.toml uv.lock ./

# Install dependencies
RUN uv sync --no-dev

# Copy application
COPY . .

CMD ["uv", "run", "python", "src/main.py"]
```

## Troubleshooting

### Common Issues

```bash
# Dependency conflicts
uv tree  # Show dependency tree
uv sync --upgrade  # Try upgrading

# Python version issues
uv python list  # Check available versions
uv python install 3.11.7  # Install specific version

# Lock file out of sync
uv lock --check  # Check if lock file is current
uv lock --upgrade  # Rebuild lock file

# Permission errors
uv cache clean  # Clear cache
rm -rf .venv  # Remove and recreate venv

# Package not found
uv add --index https://pypi.org/simple package-name
```

## UV vs Other Tools

| Feature | UV | pip | Poetry | Conda |
|---------|-----|-----|--------|-------|
| Speed | ⚡️ Fastest | Slow | Medium | Slow |
| Lock file | ✅ | ❌ | ✅ | ✅ |
| Workspaces | ✅ | ❌ | ✅ | ❌ |
| Python mgmt | ✅ | ❌ | ❌ | ✅ |
| Binary deps | ❌ | ❌ | ❌ | ✅ |

## Resources

- Official Docs: https://docs.astral.sh/uv/
- GitHub: https://github.com/astral-sh/uv
- Migration Guide: https://docs.astral.sh/uv/guides/migration/