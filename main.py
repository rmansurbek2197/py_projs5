class Meta(type):
    def __new__(cls, name, bases, dct):
        print(f"Creating class {name}")
        return super().__new__(cls, name, bases, dct)

class DynamicClass(metaclass=Meta):
    def __init__(self, name):
        self.name = name

    def greet(self):
        print(f"Hello, my name is {self.name}")

DynamicClass1 = type("DynamicClass1", (DynamicClass,), {})
DynamicClass2 = type("DynamicClass2", (DynamicClass,), {})

dc1 = DynamicClass1("John")
dc2 = DynamicClass2("Jane")

print(dc1.name)
print(dc2.name)

dc1.greet()
dc2.greet()

class DynamicClass3(metaclass=Meta):
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def greet(self):
        print(f"Hello, my name is {self.name} and I am {self.age} years old")

dc3 = DynamicClass3("Bob", 30)
print(dc3.name)
print(dc3.age)
dc3.greet()

class DynamicClass4(metaclass=Meta):
    def __init__(self, name, age, city):
        self.name = name
        self.age = age
        self.city = city

    def greet(self):
        print(f"Hello, my name is {self.name} and I am {self.age} years old from {self.city}")

dc4 = DynamicClass4("Alice", 25, "New York")
print(dc4.name)
print(dc4.age)
print(dc4.city)
dc4.greet()

DynamicClass5 = type("DynamicClass5", (DynamicClass4,), {})
dc5 = DynamicClass5("Mike", 35, "Los Angeles")
print(dc5.name)
print(dc5.age)
print(dc5.city)
dc5.greet()