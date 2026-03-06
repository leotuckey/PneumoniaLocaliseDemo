import os
from pathlib import Path
import numpy as np
from PIL import Image
import torch
from torch.utils.data import Dataset
from torchvision import transforms

try:
    import pydicom
    HAS_PYDICOM = True
except ImportError:
    HAS_PYDICOM = False


class ChestXRayDataset(Dataset):
    def __init__(self, image_dir: str, labels: dict[str, int] | None = None):
        self.image_dir = Path(image_dir)
        self.files = sorted(
            [f for f in self.image_dir.iterdir() if f.suffix in (".dcm", ".png", ".jpg")]
        )
        self.labels = labels or {}
        self.transform = transforms.Compose([
            transforms.Resize((224, 224)),
            transforms.ToTensor(),
            transforms.Normalize(mean=[0.485, 0.456, 0.406], std=[0.229, 0.224, 0.225]),
        ])

    def __len__(self) -> int:
        return len(self.files)

    def __getitem__(self, idx: int) -> tuple[torch.Tensor, torch.Tensor]:
        path = self.files[idx]

        if path.suffix == ".dcm" and HAS_PYDICOM:
            ds = pydicom.dcmread(str(path))
            arr = ds.pixel_array.astype(np.float32)
            arr = (arr - arr.min()) / (arr.max() - arr.min() + 1e-8) * 255
            img = Image.fromarray(arr).convert("RGB")
        else:
            img = Image.open(path).convert("RGB")

        tensor = self.transform(img)
        label_val = self.labels.get(path.stem, 0)
        label = torch.tensor([float(label_val)], dtype=torch.float32)
        return tensor, label
