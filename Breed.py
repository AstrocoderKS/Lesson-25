class Dog:
    Species = "Dog"
    def __init__(self, age, breed):
        self.age = age
        self.breed = breed
D1 = Dog("Alboa", "Cavapoo")
D2 = Dog("Zimo", "Golden Retriever")
print("D1 is a {}".format(D1.species))
print("D2 is also classified as a {}".format(D2.species))
print("{} is of {} colour.".format(D1.name, D1.breed))
print("{} is of {} colour.".format(D1.name, D2.breed))