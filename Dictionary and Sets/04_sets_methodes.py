s = { 1,1,2,3,5,6,8}  # repetatton is not allowed in set
print(s, type(s))

s.add(45)
print(s, type(s))
s.remove(1)   # use remove krne k liye hi hota hai but jab element nhi mlta hai to error deta hai 
print(s)
s.discard(2)  # iska bhi use remove krne k liye hii hota but isko agr value nhi milti hai to ye error nhi deta hai
print(s)
s.pop()
print(s)
s.clear()
print(s)
a= {1,2,3}
b = {3,4,5}
print(a.union(b))

# sets are unordered  => elments order doesn't matters
# sets are unindexed  => cannot access elements in index
# there is no way to change its items in sets
# sets does not contain dublicate values