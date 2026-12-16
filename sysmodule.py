import sys

# print(sys.version)                        #SHOWS YOUR PC TAGS AND DATE OF OPENING OF PC

# sys.stdout.write("Hello Python")           #ITS JUST WRITE THAT IS ON    ("  ")

# sys.stderr.write("Error message")          #SAME AS STOUT EXAMPLE

# print(sys.path)        
# 
#                   #SHOWS PATH OF  SYSTEM  

def show(x=""):
    print(x)
    return sys.stdin.readline() 

# name = sys.stdin.readline()
# print(name) 

data = show("enter number")

print(data)

print(sys.argv)

# sys.exit()                            #JUST EXIT OR CLOSE