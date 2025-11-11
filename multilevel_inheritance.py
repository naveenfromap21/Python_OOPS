class car:
    def start(self):
        print("car has started:")
    def stop(self):
        print("car has stop:")
class toyotacar(car):
    def __init__(self,brand):
        self.brand=brand
class fortuner(toyotacar):
     def __init__(self,type):
        self.type=type 
        print(f'{self.type}')      
car1 = fortuner("petrol")
car1.start()
car1.stop()
