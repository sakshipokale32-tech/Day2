'''numbers=[]
for i in range(1,6):
    num=int(input(f"Enter no {i}:"))
    numbers.append(num)

print("List:",numbers)
print("Sorted list(Ascending):",sorted(numbers))
print("Sorted list(Descending):",sorted(numbers,reverse=True))
'''

#list 2
numbers=[]
dsc=[numbers]
for i in range(1,6):
    num=int(input(f"Enter no {i}:"))
    numbers.append(num)
    #numbers.sort()
    dsc=numbers.sort(reverse=True)
print("List:",numbers)
#print("Sorted list(Ascending):",numbers)
print("Sorted list(Descending):",numbers)
