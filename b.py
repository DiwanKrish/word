def elevator(c,d):
    if c>d:
        return "down"
    elif c<d:
        return "up"
    else:
        return "yea"
c=int(input("enter"))
d=int(input("enter"))
while c!=d:
    action=elevator(c,d)
    if action=='down':
        c-=1
    elif action=='up':
        c+=1
    print("current:",c,"destination:",d)
    print(action)
print("done")
