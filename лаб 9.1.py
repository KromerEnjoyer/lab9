from PIL import Image


image= Image.open(r"D:\UserFolders\Pictures\Saved Pictures\нужные вещи.jpg")
image.show()
print(f"Формат:{image.format}")
print(f"Размер:{image.size}")
print(f"Цвет:{image.mode}")
