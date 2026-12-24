class Dog:
    def __init__(self,name,breed="None"):
        self.name = name
        self.breed = breed


class Cat:
    def __init__(self,name,color):
        self.name = name
        self.color = color

jerry = Dog("Jerry","Bulldog")
print(f"{jerry.name} is a {jerry.breed}")

whiskers = Cat("Whiskers","Orange")
print(f"{whiskers.name} is {whiskers.color}")

new_dog = Dog("Max")
print(f"{new_dog.name} is a {new_dog.breed}")


class DataValidator:
    def __init__(self):
        self.errors = []

    def validate_email(self,email):
        if "@" not in email:
            self.errors.append("Invalid email address")
            return False
        return True

    def validate_age(self,age):
        if age < 0 or age > 150:
            self.errors.append("Invalid age")
            return False
        return True

    def get_errors(self):
        return self.errors



validators = DataValidator()

validators.validate_email("testemail")
validators.validate_age(-5)

print(validators.get_errors())

