
#7.1
from PIL import Image
img = Image.open("пупупу.JPG")


width, height = img.size
cropped_img = img.crop((0, 0, img.width, img.height - 50))

cropped_img.save("cropped_postcard.jpg")
print("Обрезанная открытка сохранена как cropped_postcard.jpg")


#7.2
from PIL import Image

holidays = {
    "Новый год": "IMG_9312.JPG",
    "8 Марта": "IMG_9314.JPG",
    "День рождения": "IMG_9316.GIF",
}

print("Доступные праздники:")
for h in holidays:
    print(f"- {h}")

choice = input("К какому празднику нужна открытка? ")


if choice in holidays:
    img = Image.open(holidays[choice])
    img.show()
    print(f"Открытка для {choice} открыта.")
else:
    print("Такого праздника нет в списке.")

#7.3
from PIL import Image, ImageDraw, ImageFont
import os

holidays = {
    "Новый год": "IMG_9312.JPG",
    "8 Марта": "IMG_9314.JPG",
    "День рождения": "IMG_9316.GIF",
}


print("Доступные праздники:")
for h in holidays:
    print(f"- {h}")

holiday = input("К какому празднику нужна открытка? ")
if holiday not in holidays:
    print("Праздник не найден.")
    exit()


name = input("Введите имя того, кого хотите поздравить: ")


img = Image.open(holidays[holiday])


draw = ImageDraw.Draw(img)

try:
    font = ImageFont.truetype("arialbd.ttf", 50)
except:
    font = ImageFont.load_default()
    print("Жирный шрифт не найден, используется обычный.")

text = f"{name}, поздравляю!"


text_color = (255, 0, 0)
position = (img.width // 2 - 100, 30)

draw.text(position, text, fill=text_color, font=font)

output_filename = f"greeting_{name}_{holiday}.png"
img.save(output_filename)


img.show()
print(f"Открытка сохранена как {output_filename}")