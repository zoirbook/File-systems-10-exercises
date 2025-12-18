data=open('data/data05.txt','r')
text=data.read()
digital=[]
nondigital=[]
for i in text:
    if i.isdigit():
        digital.append(i)
    else: nondigital.append(i)
print([len(digital),len(nondigital)])