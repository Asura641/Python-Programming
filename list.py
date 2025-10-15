l1=int(input("Enter the length of list :"))
l=[]
for i in range(l1):
    l.append(int(input("Enter the element :")))
    l.copy()
    
print(l)
l.remove(int(input("Enter the element to remove : ")))
print(l)