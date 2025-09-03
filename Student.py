class KeredeskListajaConstainer:
    kerdesekListaja: list[str] = ["Mi a neved? ", "Hogy vagy?", "..."]
    kerdesekListajaLen = len(kerdesekListaja)


class Student:
    def __init__(self, id, name, age, leerettsegizett):
        self.id = id
        self.name = name
        self.age = age
        self.leerettsegizett = leerettsegizett
        self.QAParok = {}
        for i in KeredeskListajaConstainer.kerdesekListaja:
            self.QAParok[i] = "Nem tudom"



    def saveValaszokToDB(self):
        with open("data.txt", "w") as file:
            file.write(str(self.QAParok))


studen = Student(0, "Gipsz jakab", 19, True)
print(studen.id)
print(studen.name)
print(studen.QAParok)
print(studen.saveValaszokToDB())