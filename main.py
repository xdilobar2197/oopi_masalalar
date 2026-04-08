# oopi_masalalar

class Car:
    def __init__(self, color, model):
        self.color = color
        self.model = model

    def drive(self):
        print("Mashina yurmoqda")

# obyekt yaratamiz
car1 = Car("qizil", "BMW")

print(car1.color)   # qizil
car1.drive()        # Mashina yurmoqda
