file = open("Codingal.txt","r")
print(f"The Content of this File is {file.read()}")
file.close()

filew = open("Codingal.txt","w") 
filew.write("This is a File Write Operation done through Python")
filew.close()
fileA = open("Codingal.txt","a")
fileA.write("\n This is line 1 Appended \n")
fileA.write("This is line 2 Appended\n ")
fileA.close

