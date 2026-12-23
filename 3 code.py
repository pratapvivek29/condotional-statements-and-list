lst = ['apple', 'guava', 'mango', 'banana', 'kiwi']

print("Length of list is :", len(lst))
print("First Element:", lst[0])
print("Last Element:", lst[-1])

lst.append('Papaya')
print("Updated List:", lst)

lst.remove('guava')
print("Updated list :", lst)

lst.sort()
print("Sorted List:", lst)

lst.pop(1)
print("Upadated list :", lst)

lst.reverse()
print("Reversed List:", lst)

lst = lst[:4]
print("Sliced List:", lst)

lst.clear()
print("Updated List:", lst)