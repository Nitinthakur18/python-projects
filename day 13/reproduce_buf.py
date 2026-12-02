import random
dice_images = ["❶", "❷", "❸", "❹", "❺", "❻"]
dice_num=random.randint(0,5) # there 6 will give error in some cases so we have to use 5
print(dice_images[dice_num])