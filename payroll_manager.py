from employee import FullTimeEmployee, PartTimeEmployee
from file_handler import FileHandler

# --- CLASS 5: Controller Class ---
class PayrollManager:
    def __init__(self):
        self.employees = []
        self.file_handler = FileHandler()
        self.load_employees()

    def load_employees(self):
        # Reconstruct objects from JSON data
        data = self.file_handler.load_data()
        for item in data:
            if item["type"] == "FullTime":
                self.employees.append(FullTimeEmployee(item["id"], item["name"], item["salary"]))
            elif item["type"] == "PartTime":
                self.employees.append(PartTimeEmployee(item["id"], item["name"], item["rate"], item["hours"]))

    def add_employee(self):
        print("\n--- Add New Employee ---")
        name = input("Enter Name: ")
        e_id = input("Enter ID: ")
        e_type = input("Type (1: Full Time, 2: Part Time): ")

        if e_type == "1":
            salary = float(input("Enter Monthly Salary: "))
            new_emp = FullTimeEmployee(e_id, name, salary)
        elif e_type == "2":
            rate = float(input("Enter Hourly Rate: "))
            hours = float(input("Enter Hours Worked: "))
            new_emp = PartTimeEmployee(e_id, name, rate, hours)
        else:
            print("Invalid type.")
            return

        self.employees.append(new_emp)
        self.file_handler.save_data(self.employees) # Persist immediately
        print("Employee added!")

    def show_payroll(self):
        print("\n--- Current Payroll ---")
        total_payroll = 0
        for emp in self.employees:
            # Polymorphism in action: calling the same method works for both types
            salary = emp.calculate_salary()
            print(f"ID: {emp.get_id()} | Name: {emp.get_name()} | Pay: ${salary}")
            total_payroll += salary
        print(f"Total Payroll Cost: ${total_payroll}")

    def run(self):
        # Interactive Console Menu
        while True:
            print("\n=== PAYROLL SYSTEM MENU ===")
            print("1. Add Employee")
            print("2. View Payroll")
            print("3. Exit")
            choice = input("Select option: ")

            if choice == "1":
                self.add_employee()
            elif choice == "2":
                self.show_payroll()
            elif choice == "3":
                print("Exiting...")
                break
            else:
                print("Invalid choice.")