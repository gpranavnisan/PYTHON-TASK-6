'''#1.list attributes:
lst=[0,1,2,3,4,5,6,7,8,9]
lst.append(10)
print(lst)
lst.insert(3,15)
print(lst)
lst.remove(4)
print(lst)
lst.pop()
print(lst)
lst.extend([1,2,3])
print(lst)

#2.count():
l = [1,2,3,4,2,3,5,6,8,5,2,1]
n = int(input("enter the number you want to count:",))
print(l.count(n))

#3.to find index of an element:
#4.to create a list and reverse it using reverse():
l=[0,1,2,3,4,5,6,7,8,9]
l.reverse()
print(l)

#5.to order a list in ascending and decsending order:
lst=[5,6,4,3,8,7,1,2,0,9]
lst.sort()
print("in ascending order:")
print(lst)
lst.reverse()
print("in descending order:")
print(lst)

#6.to remove all elements from list using clear():
l=[0,1,2,3,4,5,6,7,8,9]
l.clear()
print(l)

#7.to copy a list to another variable using copy():
l=[0,1,2,3,4,5,6,7,8,9]
L1=l.copy()
print(L1)

#8.Tuples and its methods:
t=(3,2,5,4,1,6,9,8,7,0)
print("no. of elements:",len(t))
print("Max value:",max(t))
print("Min value:",min(t))

#9.to count number of times an element occur in a tuple:
t=(3,2,5,4,1,6,9,8,7,0,3,4,6,4,1,8)
n=int(input("enter a number from 0 to 9 to count:"))
print(t.count(n))

#10.to find index of an element in a tuple:
t=(3,2,5,4,1,6,9,8,7,0)
i=int(input("enter a number to find its index:"))
print(t.index())
'''

















