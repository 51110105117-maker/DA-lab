def add(a,b):
    sum=a+b
    multi=a*b
    return sum, multi


n1=int(input('enter a no:'))    
n2=int(input('enter a no:'))    

r1,r2 = add(n1,n2)
print(r1,r2)



def add(*num):
    total =0
    for a in num:
        ttotal= total+a
        return total
        r1 = add(10,20,30,40,50,60)
        print(r1)
