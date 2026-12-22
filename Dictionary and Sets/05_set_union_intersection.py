a = {1,2,3,4}
b = {3,4,5,6}


print(a.union(b))
print(a.intersection(b))
print(a.difference(b))
print(a.symmetric_difference(b))
a.update(b)
print(a)
a.intersection_update(b)