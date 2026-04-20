# 6-m
class City:
    def __init__(self,name, population):
        self.name = name
        self.population = population

    def show_population(self):
        print(f"{self.name} aholisi {self.population}")

c1 = City("Toshkent", "3mln")
c1.show_population()

# 7-m
class Animal:
    def __init__(self, type, sound):
        self.type = type
        self.sound = sound

    def make_sound(self):
        print(f"{self.type} {self.sound}")

a1 = Animal("It", "vovulladi")
a1.make_sound()

# 8-m
class Movie:
    def __init__(self, title, genre):
        self.title = title
        self.gerne = genre

    def info(self):
        print(f"Film: {self.title}, Janr: {self.gerne}")

m1 = Movie("Avatar", "Fantasy")
m1.info()

# 9-m
class Laptop:
    def __init__(self, model, ram):
        self.model = model
        self.ram = ram

    def show_specs(self):
        print(f"{self.model}, {self.ram} ram")

l1 = Laptop("HP", "16GB")
l1.show_specs()

# 10-m
class Teacher:
    def __init__(self, name, subject):
        self.name = name
        self.subject = subject

    def teach(self):
        print(f"{self.name} {self.subject} o'qitadi")

t1 = Teacher("Ali", "matematika")
t1.teach()
