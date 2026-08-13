import torch
import torchvision.transforms as transforms
import torch.nn.functional as F
import cv2
import PIL.Image
import numpy as np

mean = torch.Tensor([0.485, 0.456, 0.406])
std = torch.Tensor([0.229, 0.224, 0.225])

def preprocess(image):
    device = torch.device('cuda' if torch.cuda.is_available() else 'cpu')
    image = PIL.Image.fromarray(image)
    image = transforms.functional.to_tensor(image).to(device)
    image.sub_(mean.to(device)[:, None, None]).div_(std.to(device)[:, None, None])
    return image[None, ...]