# l1 = [1,2,3,4,5,6,7]

# print(l1)
# print(len(l1))

# print(l1.append(30))
# l1.append(30)
# print(l1)

# l1.extend([50,99,78])
# print(l1)

# l1[0] = 11
# print(l1)

# t1 = (1,2,3,4,5,6,7)
# t1[0] = 11
# print(t1)

# l1.insert(1,20)
# # print(l1)
# l1.insert(3,"I am a string")
# print(l1)


# l1.remove(3)
# print(l1)
# l1.pop()
# print(l1)

# l1.clear()
# print(l1)
# print(l1[0])

# l2 = [43,24,67,98,0,22,40,43]
# l2.sort()
# print(l2)

# l2.reverse()
# print(l2)

# print(l2.index(0))

# print(l2.count(43))

# c1 = l2.count(43)
# print(c1)



# l1 = [11,22,33,44,55]
# l2 = l1
# l2 = [11,22,33,44,55]
# print(l1)
# print(l2)

# l1[1] = 23
# print(l1)
# print(l2)

# print(l1 == l2)
# print(l1 is l2)

# l1 = [11,22,33,44,55]
# l2 = l1[:]

# print(l2)
# print(l1 == l2)
# print(l1 is l2)

import copy

l1 = [11,22,33,44,55]

# l2 = copy.copy(l1)
# print(l2)
# l2.append(20)
# l1.append(55)
# print(l2)
# print(l1)

# l2 = copy.deepcopy(l1)
# print(l2)
# l1.append(55)
# print(l2)
# print(l1)

# Shallow Copy
# l1 = [[11,22,33],44,55]
# l2 = copy.copy(l1)
# # print(l2)
# l1[0].append(10)
# l1.append(50)
# print(l1)
# print(l2)

# Deep Copy
l1 = [[11,22,33],44,55]
l2 = copy.deepcopy(l1)
# print(l2)
l1[0].append(10)
l1.append(50)
print(l1)
print(l2)