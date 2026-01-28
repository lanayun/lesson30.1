class myClass:

    __privateVar = 27

    def __privMeth(self):
        print("im inside class myClass")

    def hello(self):
        print("privare variable value:",myClass.__privateVar)
foo = myClass()
foo.hello()
