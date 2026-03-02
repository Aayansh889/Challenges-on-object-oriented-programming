class x:
    def __init__(self,a):
        self.a=a

    def __lt__(self,other):
        if(self.a<other.a):
            print("object 1 is less than object 2")
        else:
            print("object 1 is greater than object 2")
    def __eq__(self,other):
        if(self.a==other.a):
            print("object 1 is equal to object 2")
        else:
            print("object 1 is not equal to object 2")
ob1=x(3)
ob2=x(2)
ob1<ob2

ob3=x(4)
ob4=x(4)
ob3==ob4