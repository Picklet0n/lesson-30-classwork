L = [1,42,12,47,92,45,8,38,52,67,14]

print(L)

sum = 0

for i in L:
    sum += i

avg = sum/len(L)
print(f"The sum of the list is {sum} and the average of the list is {avg}.")

L.sort()

print(L)

print(L[0])
print(L[-1])
