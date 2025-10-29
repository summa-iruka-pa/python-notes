file = "sample.txt"

def write():
    with open(file,"w") as f:
        f.write("Hi the file is accessed and written. \n")
    f.close()
def read():
    with open(file,"r") as f:
        text = f.read()
        print(text)
    f.close()
def append():
    with open(file,"a") as f:
        f.write("This is the append text to the file. \n")
    f.close()

# write()
# append()
read()

