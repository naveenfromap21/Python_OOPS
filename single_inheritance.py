class car:
    @staticmethod
    def start():
        print("car has started:")
    def stop():
        print("car has stop:")
class toyotacar(car):
    def __init__(self,type):
        self.type=type
car1 = toyotacar("petrol")
car1.start()
        
