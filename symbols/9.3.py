from PIL import Image, ImageFilter
files = ["1.jpg", "2.jpg", "3.jpg", "4.jpg", "5.jpg"]
for file in files:
    img = Image.open(file)
    filtered = img.filter(ImageFilter.EMBOSS)
    new_name = "output/filtered_" + file
    filtered.save(new_name)
print("done :)")