"""
Vehicle Class Module
This module contains the Vehicle class for managing vehicle information.
"""


class Vehicle:
    """
    A class to represent a vehicle.
    
    Attributes:
        make (str): The manufacturer of the vehicle
        model (str): The model name of the vehicle
        year (int): The year the vehicle was manufactured
        color (str): The color of the vehicle
        mileage (float): The current mileage of the vehicle
    """
    
    def __init__(self, make, model, year, color, mileage=0):
        """
        Initialize a Vehicle object.
        
        Args:
            make (str): The manufacturer of the vehicle
            model (str): The model name of the vehicle
            year (int): The year the vehicle was manufactured
            color (str): The color of the vehicle
            mileage (float, optional): The current mileage. Defaults to 0.
        """
        self.make = make
        self.model = model
        self.year = year
        self.color = color
        self.mileage = mileage
    
    def drive(self, distance):
        """
        Add distance to the vehicle's mileage.
        
        Args:
            distance (float): The distance driven
        """
        self.mileage += distance
        print(f"Drove {distance} miles. Total mileage: {self.mileage}")
    
    def get_info(self):
        """
        Get formatted information about the vehicle.
        
        Returns:
            str: A formatted string with vehicle information
        """
        return f"{self.year} {self.make} {self.model} ({self.color}) - {self.mileage} miles"
    
    def __str__(self):
        """String representation of the vehicle."""
        return self.get_info()
    
    def __repr__(self):
        """Official string representation of the vehicle."""
        return f"Vehicle('{self.make}', '{self.model}', {self.year}, '{self.color}', {self.mileage})"


if __name__ == "__main__":
    # Example usage
    car1 = Vehicle("Toyota", "Camry", 2020, "Blue", 15000)
    print(car1)
    car1.drive(100)
    
    car2 = Vehicle("Honda", "Civic", 2022, "Red")
    print(car2)
