import random

with open('name_list.txt', 'r') as file:
    names = file.readlines()

names = [name.strip() for name in names]
selected_name = random.choice(names)
print(f"随机选中的名字是: {selected_name}")
