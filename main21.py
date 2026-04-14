file = open("codingal.txt","r")
print(file.read())
file.close()

fw=open("codingal.txt","w")
fw.write("Codingal is a great platform to learn coding.")
fw.close()

fa=open("codingal.txt","a")
fa.write("Codingal provides coding courses to learn coding.")
fa.close()

f=open("codingal.txt","r")
counter=0
content=f.read()
clist=content.split("\n")
for i in clist:
    if i:
        counter+=1
print("Number of lines in the file is:",counter)
