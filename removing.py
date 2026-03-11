def remove_every_other(my_list):
    return my_list[::2]

items = ["Keep", "Remove", "Keep", "Remove", "Keep", "Remove"]

result = remove_every_other(items)

print(result)