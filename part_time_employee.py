from employee import Employee

# --- CHILD CLASS 2 ---
class PartTimeEmployee(Employee):
    def __init__(self, emp_id, name, hourly_rate, hours_worked):
        super().__init__(emp_id, name)
        self.__hourly_rate = hourly_rate
        self.__hours_worked = hours_worked

    # Polymorphism: Returns calculated rate * hours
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