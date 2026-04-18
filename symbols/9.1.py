from PIL import Image
img = Image.open('1.jpg')
print("размер:",img.size)
print("формат:",img.format)
print("цветовая модель:",img.mode)
img.show()