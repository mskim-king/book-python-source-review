# 튜플과 집합
point = (3, 4)
x, y = point
print(x, y)

tags = ["a", "b", "a", "c", "b"]
unique = set(tags)
print(sorted(unique), len(unique))

A = {1, 2, 3}
B = {2, 3, 4}
print(sorted(A & B), sorted(A | B), sorted(A - B))
print(2 in A)
