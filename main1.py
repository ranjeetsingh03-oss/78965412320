file=open("codingal.txt","r")
couter=0
content=file.read()
colist=content.split("\n")
for i in colist:
    if i:
        couter+=1
print("The number of lines in the file is:",couter)
file.close()    