numbers=[]
add=0
for i in range(1,6):
    num=int(input(f"Enter no {i}:"))
    numbers.append(num)
    add+=num  
print("List:",numbers)
print("Addition:",add)
print("Average:",add/len(numbers))