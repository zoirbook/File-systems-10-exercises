data=open('data/data08.txt','r')
text=data.read()
newlst=[]
for i in text:
    if i.isdigit():
        newlst.append(int(i))
print(max(newlst))