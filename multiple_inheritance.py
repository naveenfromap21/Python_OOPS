class car:
    @staticmethod
    def start():
        print("car has started:")
    def stop():
        print("car has stop:")
class toyotacar:
    def __init__(self,type):
        self.type=type
class fortuner(car,toyotacar):
    def __init__(self,cost,brand):
        self.cost=cost
        self.brand=brand        
car1 = toyotacar("petrol")
car1.start()
        