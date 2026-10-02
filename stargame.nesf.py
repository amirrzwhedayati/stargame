import random
import time

shapes = ["triangle", "square", "circle", "rectangle"]

correct = 0
wrong = 0

start_time = time.time()
game_time = 60

def create_level():
    common_shape = random.choice(shapes)
    different_shape = random.choice(
        [shape for shape in shapes if shape != common_shape]
    )

    objects = [common_shape] * 10

    target = random.choice(0, 9)
    objects[target] = different_shape

    random.shuffle(objects)

    target = objects.index(different_shape)

    return objects, target

while time.time() - start_time < game_time:
    objects, target = create_level()

    print("\nشکل‌ها:")
    for i, shape in enumerate(objects):
        print(i, shape)

    answer = int(input("شماره شکل متفاوت را وارد کن: "))

    if answer == target:
        correct += 1
        print("درست!")
    else:
        wrong += 1
        print("غلط!")

print("\nبازی تمام شد!")
print("تعداد پاسخ‌های درست:", correct)
print("تعداد پاسخ‌های غلط:", wrong)