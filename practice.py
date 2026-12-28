name = "Rakesh"
pages = 7
minutes = 30.5
goal_met = pages >=10
note = "Short session"

if note is None:
    print(f"{name} read {pages} pages in {minutes} minutes")
else:
    print(f"{note}")
print(type(pages))
print(goal_met)


