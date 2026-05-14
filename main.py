file=open("codingal.txt",'r')
print(file.read())
file.close()

file1=open("codingal.txt",'r')
print("reading this file..../n")
print(file1.read(2))
file1.close()

filea=open("codingal.txt",'a')
filea.write("Hello i am cody , i am 11 years old")
filea.close()
