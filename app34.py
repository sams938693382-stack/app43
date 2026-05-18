class Car:
    def __init__(self, model, color, speed):
        self.model = model
        self.color = color
        self.speed = speed
        self.engine = False

    def info(self):
        print(self.model)
        print(self.color)
        print(self.speed)

    def start(self):
        self.engine = True
        print("Motor yoqildi")

    def stop(self):
        self.engine = False
        print("Motor o'chdi")

    def drive(self, km):
        if self.engine:
            print("Yurdi:", km)
        else:
            print("Motor yoqilmagan")

    def boost(self):
        self.speed += 20
        print("Tezlik:", self.speed)

    def brake(self):
        print("Tormoz")

    def paint(self, color):
        self.color = color
        print("Yangi rang:", self.color)

    def horn(self):
        print("Bip bip")

    def race(self, other):
        print(self.model, "vs", other.model)


c1 = Car("BMW", "Qora", 200)
c2 = Car("Audi", "Oq", 180)

c1.info()
c1.start()
c1.drive(50)
c1.boost()
c1.paint("Kok")
c1.horn()
c1.race(c2)
c1.stop()