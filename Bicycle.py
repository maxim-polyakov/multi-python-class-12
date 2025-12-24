from Transport import Transport
class Bicycle(Transport):
    def start_engine(self):
        print("Велосипед не имеет двигателя")

    def stop_engine(self):
        print("Велосипед остановлен")