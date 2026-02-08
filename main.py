file=open("codingal.txt")
print(file.read())
file.close()    

filewrite=open("codingal.txt","w")
filewrite.write("The file is now in write mode...")
filewrite.write("Codingal is really good")
print(filewrite) # This will give an error because the file is in write mode, not read mode.
filewrite.close()

fileappend=open("codingal.txt","a")
fileappend.write("This line is added in append mode.")
fileappend.write("Codingal is the best platform for learning coding.")
fileappend.close()