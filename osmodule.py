import os

# print(os.name)
# print(os.getcwd())                            #file location

# os.mkdir("MyFolder")                          #CREATES  new folder in vscode 
# print(os.listdir())                           #gives name of our all files that stores in vs code 


# os.rename("theory.py", "sanjeevsirtest.py")        #CHANGES FILE NAME BUT YOU NEED TO GIVE OLD AND NEW NAME

# os.rmdir("MyFolder")                       #REMOVE THE FILE 

os.chdir("MyFolder")                                          
print(os.getcwd())

os.chdir("..")

fd = os.open("demo.txt", os.O_CREAT | os.O_WRONLY)
os.close(fd)
