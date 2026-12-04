class Parrot:
    species = "Bird"
    def __init__(self, name, colour):
        self.name = name
        self.colour = colour
Ob1 = Parrot("Iago", "red")
Ob2 = Parrot("Eplo", "blue")
print("Ob1 is a {}".format(Ob1.species))
print("Ob2 is also classified as a {}".format(Ob2.species))
print("{} is of {} colour.".format(Ob1.name, Ob1.colour))
print("{} is of {} colour.".format(Ob2.name, Ob2.colour))