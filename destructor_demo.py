class Demo:
    def __init__(self):
        self.status = "Alive"
        print("Object status:", self.status)

    def __del__(self):
        print("Destructor called: Object is destroyed")

obj = Demo()
del obj
