# 1. Create a parent vehicle class
class Vehicle:
    def __init__(self, make, model, year):
        self.make = make
        self.model = model
        self.year = year

    def start_engine(self):
        return f"The engine of the {self.year} {self.make} {self.model} is now running."

    def display_info(self):
        return f"Vehicle: {self.year} {self.make} {self.model}"


# 2. Build a child car class that inherits parent features
class Car(Vehicle):
    def __init__(self, make, model, year, number_of_doors):
        # 4. Use super() to initialize parent attributes
        super().__init__(make, model, year)
        self.number_of_doors = number_of_doors

    # 3. Override a method from the parent class
    def display_info(self):
        # Combining parent class method functionality with child specific features
        parent_info = super().display_info()
        return f"{parent_info} (Car with {self.number_of_doors} doors)"


# --- Demonstration of the implementation ---

# Create an instance of the child class (Car)
my_car = Car("Toyota", "Camry", 2024, 4)

print("--- Testing Functionality ---")
# Testing inherited method
print(my_car.start_engine())

# Testing overridden method
print(my_car.display_info())

print("\n--- Inheritance Relationship Check ---")
# 5. Check the inheritance relationship with issubclass()
is_child_class = issubclass(Car, Vehicle)
print(f"Is 'Car' a subclass of 'Vehicle'?: {is_child_class}")
