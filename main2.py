filer=open("codingal.txt","r")
print("File in the Reading Mode")
print(filer.read())
filer.close()

filew=open("codingal.txt",'w')
print("File in the writing mode")
filew.write("and apple is strong")
filew.close()

filea=open("codingal.txt",'a')
print("File in the APPEND mode ")
filea.write("Hello i am a dangearous doctor")
filew.close()

