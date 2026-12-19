class kendaraan:
    ## abstrak method
    def jalan(self):
        pass

class Car(kendaraan):
    version = "1.0"
    note = "made in china"
   
   
    def __init__(self, name, manufacturer, year, description):
        self.name = name
        self.manufacturer = manufacturer
        self.year = year
        self.description= description


    def info(self):
        print(f"Car name: {self.manufacturer} {self.name}")
        print(f"Description: {self.description}")
        print(f"Year released: {self.year}")
       




car1 = Car("M3 GTR", "BMW",  2001,"Mobil BMW")
car1.info()
car1.jalan()


print(isinstance(car1, kendaraan))

