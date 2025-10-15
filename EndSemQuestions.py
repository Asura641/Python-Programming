l=[1,2,3,"hai","hello",5,6,7]
l.remove("hai")
print(l)

l=[1,2,3,"hai","hello",5,6,7]
l.clear()
print(l)

l=[1,2,3,"hai","hello",5,6,7]
l.pop(4)
print(l)

l=[1,2,3,"hai","hello",5,6,7]
del l[3]
del l[4:6]
print(l)

odd =[1,9]
odd.insert(1,3)
print(odd)

my_list=['p','r','o','b','l','e','m']
print('c' not in my_list)
print('p' in my_list)

d={1:"Abhishek",2:"Amrita",3:"Reshma",4:"Vineeth",5:"Anju"}
print("Dictionary : ", d)
print("Dictionary key : ",d.keys())
print("Dictionary values : ",d.values())
print("Dictionary items : " , d.items())

tuple1=(1,2,3)
tuple2=(4,5,6)
t=tuple1+tuple2
t1=tuple1*2

print(t)
print(t1)
print(2 in tuple1)
print(10 in tuple2)




