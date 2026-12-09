import colorgram

rgb_color=[]
colors = colorgram.extract('day 18/project.py/image.jpg', 10)
for color in colors:
    r=color.rgb.r
    g=color.rgb.g       
    b=color.rgb.b
    new_color=(r,g,b)
    rgb_color.append(new_color)
print(rgb_color)
# rgb_colors=[(233, 233, 232), (237, 232, 234), (231, 233, 238), (225, 233, 228), (207, 160, 83), (55, 88, 129), (144, 91, 41), (138, 27, 47), (221, 207, 106), (133, 176, 202)]