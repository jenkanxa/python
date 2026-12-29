class Example:
   
    def show(self, a=None, b=None):
        if(a == None and b == None):
            print("no arguments")
        elif( b == None):
            print(f"single arguments:{a}")
        else:
            print(f"Two arguments:{a}, {b}")


obj = Example()

obj.show()
        
