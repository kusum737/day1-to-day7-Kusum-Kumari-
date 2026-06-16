
f=open("test.txt","w")
f.write("helllo world")
f.close()
print("file created !")


# for reading the file
f=open("test.txt","r")
constant=f.read()
print(constant)
f.close

# Data append
f=open("test.txt","a")
f.write("\n new line add")
f.close()
print("DAta added")


with open("student.txr",'w') as file: # with keyword is used as a context manager to automatically handle system resources like opening and closing files
    f.write("kusum-85\n")
    f.write("bidish-82\n")
    f.write("Raunit-83\n")
print("saved data")

try:
    data=file.read()
finally:
    file.close()   # guarantees the file closes even if an
    
    
with open("example.txt","r") as file:
    data=file.read()
    print(data)
    
    
# the file is automatically closed right here!