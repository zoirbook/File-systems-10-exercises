data=open('data/data06.txt','r')
text=data.read().split('\n')
lst=[]
for i in text:
  lst.append(len(i))
print(lst)