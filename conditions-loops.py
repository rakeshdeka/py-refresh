# pages = 12

# if pages < 10:
#     print("Short")
# else:
#     print("Hi I am Else")


# pages = 7

# if pages == 0:
#     print("Rest")
# elif pages < 10:
#     print("Short")
# else:
#     print("Goal met")

# for loop

# for count in [12, 0, 8]:
#     print(count)

# for day in range(1, 4):
#     print(day)

# remaining = 3

# while remaining > 0:
#     print(remaining)
#     remaining -= 1


# for count in [0, 8, 12, 5]:
#     if count == 0:
#         continue
#     if count >=10:
#         break
#     print(count)

# pages = [12, 0, 8, 20]
# print([n for n in pages if n >= 10])  # List comprehension


pages = [12, 0, 8, 20]
for count in pages:
    if count == 0:
        print("Rest")
    elif count < 10:
        print("Short")
    else:
        print("Goal met")
print([n for n in pages if n >= 10])
total = 0
i = 0
while total < 20 and i < len(pages):
    total += pages[i]
    i += 1
print(total, i)



