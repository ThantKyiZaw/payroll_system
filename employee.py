from abc import ABC, abstractmethod

# --- CLASS 1: Abstract Base Class (ABSTRACTION) ---
class Employee(ABC):
    def __init__(self, emp_id, name):
        # --- ENCAPSULATION: Private attributes (using __) ---
        self.__emp_id = emp_id  # Cannot be accessed directly outside
        self.__name = name

    # Getters to access private data safely
    def get_id(self):
        return self.__emp_id

    def get_name(self):
        return self.__name

    # Abstract method forces child classes to implement their own logic
    @abstractmethod
    def calculate_salary(self):
        pass

    @abstractmethod
    def get_details(self):
        pass

# --- CLASS 2: Child Class (INHERITANCE) ---
class FullTimeEmployee(Employee):
    def __init__(self, emp_id, name, monthly_salary):
        super().__init__(emp_id, name) # Inherit ID and Name from Parent
        self.__monthly_salary = monthly_salary # Private attribute

    # --- POLYMORPHISM: Same method name, different behavior ---
    def calculate_salary(self):
        return self.__monthly_salary

    def get_details(self):
        return {
            "type": "FullTime",
            "id": self.get_id(),
            "name": self.get_name(),
            "salary": self.__monthly_salary
        }

# --- CLASS 3: Child Class (INHERITANCE) ---
class PartTimeEmployee(Employee):
    def __init__(self, emp_id, name, hourly_rate, hours_worked):
        super().__init__(emp_id, name)
        self.__hourly_rate = hourly_rate
        self.__hours_worked = hours_worked

    # --- POLYMORPHISM: Overriding method with different math ---
    def calculate_salary(self):
        return self.__hourly_rate * self.__hours_worked

    def get_details(self):
        return {
            "type": "PartTime",
            "id": self.get_id(),
            "name": self.get_name(),
            "rate": self.__hourly_rate,
            "hours": self.__hours_worked
        }