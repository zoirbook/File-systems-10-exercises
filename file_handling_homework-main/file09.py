def func(data:str):
    data=open(data,'r')
    text=data.read()
    newlst=[]
    for i in text:
        if i.isdigit():
            newlst.append(int(i))
    return min(newlst)

print(func('data/data09.txt'))

# Read data from file