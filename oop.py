class Car:
    def __init__(self, model):
        self.model = model
        self.running = False

    def start(self):
        if self.running:
            print(f"{self.model} вже запущено.")
            return

        self.running = True
        print(f"{self.model} запущено.")

    def stop(self):
        if not self.running:
            print(f"{self.model} вже зупинено.")
            return

        self.running = False
        print(f"{self.model} зупинено.")


car = Car("Tesla Model S")
car.start()
car.stop()
