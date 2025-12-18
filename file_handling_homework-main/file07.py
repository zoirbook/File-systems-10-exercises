data=open('data/data07.txt','r')
text=data.read()
newlst=[]
for i in text:
    if i.isdigit():
        newlst.append(int(i))
print(sum(newlst))