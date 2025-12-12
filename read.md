# TorchVideoFolder

A minimal, lightweight, PyTorch-compatible dataset loader for videos — inspired by `torchvision.datasets.ImageFolder`, but built specifically for video classification tasks.

This package includes:

- **`find_classes()`** – Automatically discovers class folders.
- **`ImageFolderCustom`** – Minimal image dataset loader.
- **`VideoFolderCustom`** – Video dataset loader that:
  - Supports `.mp4`, `.avi`, `.mov`, `.mkv`
  - Extracts clips based on duration (default: 1 second)
  - Applies transforms to each frame
  - Returns stacked tensors shaped `(T, C, H, W)`
  - Fully compatible with `torch.utils.data.DataLoader`

---

## 📁 Dataset Folder Structure

Your dataset **must** follow the same structure as `ImageFolder`:

dataset_root/
class1/
video1.mp4
video2.avi
class2/
video3.mov
video4.mp4

Each folder is treated as a class.  
Each video belongs to the class of its parent folder.

---

## 📦 Installation

(For now, manual installation)

💡 Why This Package Exists

PyTorch does not provide a simple, ImageFolder-style dataset loader for videos.

TorchVideoFolder gives you:

predictable folder-based loading

clean class indexing

compatibility with all torchvision transforms

minimal dependency footprint

Perfect for:

video classification

deepfake detection

AI-generated video detection

action recognition

research experiments

->example of viewing individual frames for visualization.

![alt text](image.png)
