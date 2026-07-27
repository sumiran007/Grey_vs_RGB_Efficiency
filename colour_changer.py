from PIL import Image
from torchvision import transforms
import os
transform = transforms.Compose([
    transforms.Grayscale(num_output_channels=1),
    transforms.ToTensor(),
])
filename_list = []
filenames = os.listdir("grape/images/train")
# print(filenames)
for i in range(len(filenames)):
    filename_list.append(filenames[i])
    img = Image.open(f"grape/images/train/{filenames[i]}").convert("L")
    print(img)
    img.save(f"grape/images/grey_train/{filenames[i]}")
# print(filename_list)
# for i in range(1, len(filenames)+1):

# tensor = transform(img)
# print(tensor.shape)

