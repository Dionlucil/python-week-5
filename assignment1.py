# Assignment 1: Design Your Own Class 

class Smartphone:
    # Constructor (__init__) to initialize attributes
    def __init__(self, brand, model, storage, battery):
        self.brand = brand
        self.model = model
        self.__storage = storage   # private attribute (encapsulation)
        self.battery = battery

    # Method to display phone info
    def phone_info(self):
        print(f" {self.brand} {self.model} - Battery: {self.battery}%")

    # Encapsulation: Getter and Setter for storage
    def get_storage(self):
        return self.__storage

    def set_storage(self, storage):
        if storage > 0:
            self.__storage = storage
        else:
            print(" Storage must be positive!")

# Inheritance: SmartphonePro inherits from Smartphone
class SmartphonePro(Smartphone):
    def __init__(self, brand, model, storage, battery, camera_quality):
        super().__init__(brand, model, storage, battery)  # Call parent constructor
        self.camera_quality = camera_quality

    # Method unique to SmartphonePro
    def pro_feature(self):
        print(f" {self.model} has a {self.camera_quality} MP camera!")

# --- Testing the classes ---
phone1 = Smartphone("Samsung", "Galaxy S21", 128, 85)
phone1.phone_info()
print("Storage:", phone1.get_storage())  # using getter

pro_phone = SmartphonePro("Apple", "iPhone 15 Pro", 256, 90, 48)
pro_phone.phone_info()
pro_phone.pro_feature()
