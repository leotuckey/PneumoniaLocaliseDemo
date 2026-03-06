import torch
import torch.nn as nn
from torchvision import models


def create_model(pretrained: bool = True) -> nn.Module:
    model = models.resnet18(weights=models.ResNet18_Weights.DEFAULT if pretrained else None)
    model.fc = nn.Linear(512, 1)
    return model


def get_criterion() -> nn.Module:
    return nn.BCEWithLogitsLoss()


def get_optimizer(model: nn.Module, lr: float = 1e-4) -> torch.optim.Optimizer:
    return torch.optim.Adam(model.parameters(), lr=lr)
