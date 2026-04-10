# 1-m
roy = [1, 2, 3, 4, 5]
print(roy)

t = list(map(lambda el: el ** 2, roy))
print(t)


# 2-m
roy = ["salom dunyo"]
print(roy)

t = list(map(lambda el: el.upper(), roy))
print(t)


# 3-m
roy = [1, 2, 3, 4, 5]
print(roy)

t = list(map(lambda el: el ** 2, roy))
print(t)


# 4-m
roy = ["salom dunyo"]
print(roy)

t = list(map(lambda el: len(el), roy))
print(t)


# 5-m
roy = [1, 2, 3, 4, 5]
roy2 = [1, 2, 3, 4, 5]
print(roy)
print(roy2)

t = list(map(lambda a,b: a + b, roy, roy2))
print(t)


# 6-m
roy = [1, 2, 3, 4, 5]
print(roy)

t = list(map(lambda el: el * 0.6, roy))
print(t)


# 7-m
roy = ["salom dunyo"]
print(roy)

t = list(map(lambda el: el[::-1], roy))
print(t)


# 8-m
roy = [1, 2, 3, 4, 5]
print(roy)

t = list(map(lambda el: el ** 3, roy))
print(t)


# 9-m
roy = ["salom dunyo"]
print(roy)

t = list(map(lambda el: el[0], roy))
print(t)


# 10-m
roy = [1, 2, 3, 4, 5]
roy2 = [1, 2, 3, 4, 5]
print(roy)
print(roy2)

t = list(map(lambda a, b: a * b,roy,  roy2))
print(t)
