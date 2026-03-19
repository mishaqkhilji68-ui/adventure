class parrot:
    speicies="birds"
    def __init__ (self,name,age):
        self.name=name
        self.age=age
blu=parrot("blu",10)
woo=parrot("woo",15)
print("the name of the parrot is",blu.name)
print("the age of the parrot is",blu.age)
print("the name of the parrot is",woo.name)
print("the age of the parrot is",woo.age)
print("both are",blu.speicies)
