# --- ENTRY POINT ---
from payroll_manager import PayrollManager

if __name__ == "__main__":
    # Create the application instance
    app = PayrollManager()
    # Start the application
    app.run()