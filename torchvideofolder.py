#creating own ImageFolder function
#############################################################

import os
import pathlib
import torch
from PIL import Image
from torch.utils.data import Dataset
from torchvision import transforms
from typing import Tuple, Dict ,List


#if we pass a file path it should return class name as a list and turn it into dictionary


def find_classes(directory:str) -> Tuple[List[str], Dict[str,int]]:

  """Finds the class folder names in a target directory."""

  #1 get class name by scanning the target directory

  classes=sorted(entry.name for entry in os.scandir(directory) if entry.is_dir())

  # raise error if class names could not be found

  if not classes:
    raise FileNotFoundError(f"Couldn't find any classes in {directory}")

  #create a dictionary of index labels

  class_to_idx={class_name:i for i,class_name in enumerate(classes)}

  return classes,class_to_idx


#creating our own image folder



class ImageFolderCustom(Dataset):

  #initialize our custom dataset
  def __init__(self,
               target_dir:str,
               transform=None):
    self.paths= list(pathlib.Path(target_dir).glob("*/*.jpg")) ### format
    self.transform=transform
    self.classes, self.class_to_idx=find_classes(target_dir)
  def load_image(self,index:int) -> Image.Image:
    "Loads and returns PIL image."
    image_path=self.paths[index]

    return Image.open(image_path)

  def __len__(self)->int:
    """returns the total number of samples."""
    return len(self.paths)

  def __getitem__(self,index:int)->Tuple[torch.Tensor,int]:
    """returns one sample of data, data and label (x,y)"""

    img=self.load_image(index)
    class_name=self.paths[index].parent.name
    class_idx=self.class_to_idx[class_name]

    if self.transform:
      return self.transform(img), class_idx

    else:
      return img,class_idx









