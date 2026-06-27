class Test(object):
    def __init__(self, name):
        self.name = name

    def __str__(self):
        return f"Test({self.name})"
    
    def __or__(self, other):
        return Myse(self,other)
    

class Myse(object):
    def __init__(self,*args):
        self.se = []
        for arg in args:
            self.se.append(arg)

    def __or__(self, other):
        self.se.append(other)
        return self
    
    def run(self):
        for arg in self.se:
            print(arg)

    
if __name__ == "__main__":
    a = Test("a")
    b = Test("b")
    c = Test("c")
    k = Test("k")

    d = a | b | c | k
    d.run()
    print(type(d))
