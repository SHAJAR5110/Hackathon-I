# PyTorch Project Template

## Directory Structure
```
pytorch-project/
├── pyproject.toml
├── uv.lock
├── .python-version
├── README.md
├── .gitignore
├── .env.example
├── src/
│   ├── __init__.py
│   ├── models/
│   │   ├── __init__.py
│   │   └── model.py
│   ├── data/
│   │   ├── __init__.py
│   │   └── dataset.py
│   ├── training/
│   │   ├── __init__.py
│   │   └── trainer.py
│   ├── utils/
│   │   ├── __init__.py
│   │   └── config.py
│   └── config/
│       └── config.yaml
├── scripts/
│   ├── train.py
│   └── inference.py
├── tests/
│   └── test_model.py
└── notebooks/
    └── exploration.ipynb
```

## pyproject.toml
```toml
[project]
name = "pytorch-project"
version = "0.1.0"
description = "PyTorch training project"
requires-python = ">=3.11"
dependencies = [
    "torch>=2.1.0",
    "torchvision>=0.16.0",
    "pytorch-lightning>=2.1.0",
    "wandb>=0.16.0",
    "pydantic>=2.5.0",
    "pydantic-settings>=2.1.0",
    "pyyaml>=6.0",
    "tqdm>=4.66.0",
]

[project.optional-dependencies]
dev = [
    "pytest>=7.4.0",
    "pytest-cov>=4.1.0",
    "ruff>=0.1.0",
    "mypy>=1.7.0",
    "black>=23.11.0",
]

[tool.ruff]
line-length = 100
target-version = "py311"

[tool.mypy]
python_version = "3.11"
strict = true
```

## src/models/model.py
```python
import torch
import torch.nn as nn
from typing import Tuple

class ImageClassifier(nn.Module):
    """Image classification model."""
    
    def __init__(
        self,
        num_classes: int,
        input_channels: int = 3,
        hidden_dim: int = 512,
    ) -> None:
        super().__init__()
        
        self.features = nn.Sequential(
            nn.Conv2d(input_channels, 64, 3, padding=1),
            nn.BatchNorm2d(64),
            nn.ReLU(inplace=True),
            nn.MaxPool2d(2, 2),
            
            nn.Conv2d(64, 128, 3, padding=1),
            nn.BatchNorm2d(128),
            nn.ReLU(inplace=True),
            nn.MaxPool2d(2, 2),
            
            nn.Conv2d(128, 256, 3, padding=1),
            nn.BatchNorm2d(256),
            nn.ReLU(inplace=True),
            nn.AdaptiveAvgPool2d((1, 1)),
        )
        
        self.classifier = nn.Sequential(
            nn.Dropout(0.5),
            nn.Linear(256, hidden_dim),
            nn.ReLU(inplace=True),
            nn.Dropout(0.5),
            nn.Linear(hidden_dim, num_classes),
        )
    
    def forward(self, x: torch.Tensor) -> torch.Tensor:
        x = self.features(x)
        x = torch.flatten(x, 1)
        x = self.classifier(x)
        return x
```

## scripts/train.py
```python
import torch
from pathlib import Path
from src.models.model import ImageClassifier
from src.training.trainer import Trainer
from src.data.dataset import get_dataloaders
import wandb

def main() -> None:
    # Configuration
    config = {
        "batch_size": 32,
        "epochs": 100,
        "learning_rate": 0.001,
        "num_classes": 10,
        "device": "cuda" if torch.cuda.is_available() else "cpu",
    }
    
    # Initialize wandb
    wandb.init(project="pytorch-project", config=config)
    
    # Create dataloaders
    train_loader, val_loader = get_dataloaders(
        batch_size=config["batch_size"]
    )
    
    # Create model
    model = ImageClassifier(num_classes=config["num_classes"])
    
    # Create trainer
    trainer = Trainer(
        model=model,
        train_loader=train_loader,
        val_loader=val_loader,
        device=config["device"],
    )
    
    # Train
    trainer.train(
        epochs=config["epochs"],
        checkpoint_dir=Path("models/checkpoints"),
    )

if __name__ == "__main__":
    main()
```

## .env.example
```bash
WANDB_API_KEY=your_wandb_key_here
DATA_DIR=./data
MODEL_DIR=./models
DEVICE=cuda
```

## Setup Instructions
```bash
# Clone or create project
uv init pytorch-project
cd pytorch-project

# Copy template files
# ... (copy all files above)

# Set Python version
uv python pin 3.11

# Install dependencies
uv sync

# Copy environment file
cp .env.example .env
# Edit .env with your API keys

# Run training
uv run python scripts/train.py
```