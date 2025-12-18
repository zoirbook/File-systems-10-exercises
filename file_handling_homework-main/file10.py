

def func(data:str):
    data=open(data,'r')
    text=data.read().split('\n')
    lst=[]
    for i in text:
      lst.append(len(i))
    return max(lst)

print(func('data/data10.txt'))