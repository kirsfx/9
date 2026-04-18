from PIL import Image
img = Image.open('3.jpg')
w , h = img.size
small=img.resize((w // 3, h // 3))
small.save("3_small.jpg")

wr=img.transpose(Image.FLIP_LEFT_RIGHT)
wr.save("3wr.jpg")

rw=img.transpose(Image.FLIP_TOP_BOTTOM)
rw.save("3rw.jpg")