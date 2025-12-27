class Alpha:
    def fun1(self):
        print("i am alpha")
class Beta(Alpha):
    print("i am beta")
class Gamma(Beta):
    pass
g=Gamma()
