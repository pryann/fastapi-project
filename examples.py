CONST_VALUE = "DO NOT TOUCH THIS VALUE"


class Person:
    __slots__ = ["name"]

    __p = "akármi"

    def __init__(self, name: str):
        self.name = name

    def __priv(self):
        print("This is a private method")


p = Person("John")
# print(p.__priv())
# 'Person' object has no attribute '__p'#
# print(p.__p)
print(p._Person__p)
# Person' object has no attribute '__priv'
# p.__priv()
p._Person__priv()
# p.hobbies = ["sdfsf"]
# print(p.hobbies)
