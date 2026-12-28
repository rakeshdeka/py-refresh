# list
# pages = [12, 8 , 12, 5];

# dictionary

# session = {"day": "Mon", "pages": 12}

# tuple

# book =("The Time Machine", "H. G. Wells")

# print(book[0])

# print(book.index("The Time Machine"))

# Set

# is this value present

# days ={"Mon", "Mon", "True"}


book = ("The Time Machine", "H. G. Wells")
sessions=[
    {"day": "Saturday", "pages": 20},
    {"day": "Friday", "pages": 10},
    {"day": "Thursday"}
]

# days = {s["day"] for s in sessions}
# print(book[1], len(sessions), len(days))
# print(sessions[-1].get("pages", 0))

sessions.append({"day": "Wednesday", "pages": 15})

print(f"{sessions}")

days = {session["day"] for session in sessions}
print(len(sessions), len(days))
print(f"Last Session Pages {sessions[-1].get("pages", 0)}")

# append() — adding an item to a list.
# len() — counting items.
# .get() — retrieving dictionary values.
# Positive indexing -	book[1]
# Negative indexing -	sessions[-1]
# Set comprehension -	"{s[""day""] for s in sessions}"