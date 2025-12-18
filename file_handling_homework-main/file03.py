data=open('data/data03.txt','r')
text=data.read()
newlst=[]
for i in text:
    if i.isdigit():
        newlst.append(i)
print(newlst)