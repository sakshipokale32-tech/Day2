numbers=[]
for i in range(1,6):
    num=int(input(f"Enter no {i}:"))
    numbers.append(num)

print("List:",numbers)
print("Minimum:",min(numbers))
print("Maximum:",max(numbers))