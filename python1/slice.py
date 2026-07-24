#index[0 ,1 , 2, 3, 4, 5, 6, 7, 8]
arr = [9 ,8 ,7 ,6 , 5, 4, 3, 2, 1]
#index[-9,-8,-7,-6,-5,-4,-3,-2,-1]

#syntax :- arr[start:stop:step]
print(arr[:5])#0-4
print(arr[3:])#3-last
print(arr[2:6])#2-5
print(arr[2:7:2])#2-4-6

print(arr[::-1]) #reverse order 
print(arr[-8:-2])

#to add 2 list
a1=[1,2,3]; a2=[4,5,6]
arr = a1+ a2
print(arr)

#multiply
arr = a1*3
print(arr)

#remove dublicate
arr=a1*3
print(arr)
arr1 = set(arr)
print(arr)

#set----list(do type casting)
arr=a1*3
print(arr)
arr1 = list(set(arr))
print(arr)



