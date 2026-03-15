def palind(r):
    e=len(r) -1
    s=0
    while s<e:
        if r[s]!= r[e]:
            return False
        s+=1
        e-=1
    return True
r=(1, 2, 3 , 2 , 1)
if palind(r)==True:
    print("It is a palindrom ")
else:
    print("It is not a palindrom ")