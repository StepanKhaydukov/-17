n = int(input())
forms = {}

for i in range(n):
    line = input().split()
    form = line[0]  
    items = line[1:]

    for item in items:
        forms[item] = form

search_item = input()

if search_item in forms:
    print(forms[search_item])
else:
    print(search_item)