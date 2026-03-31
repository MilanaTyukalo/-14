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
    font = ImageFont.truetype("Impact.ttf", 30)
except:
    font = ImageFont.load_default()
    print("Жирный шрифт не найден, используется обычный.")

text = f"{name}, кайфуй!"


text_color = (255, 0, 0)
position = (img.width // 2 - 100, img.height // 2 + 200)

draw.text(position, text, fill=text_color, font=font)

output_filename = f"greeting_{name}_{holiday}.png"
img.save(output_filename)


img.show()
print(f"Открытка сохранена как {output_filename}")