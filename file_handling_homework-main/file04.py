data=open('data/data04.txt','r')
text=data.read()
newlst=[]
for i in text:
    if not i.isdigit():
        newlst.append(i)
print(newlst)