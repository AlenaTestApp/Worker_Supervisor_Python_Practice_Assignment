"""Workers and Supervisors
Program expands Employee class with two sub classes: ProductionWorker & ShiftSupervisor
ProductionWorker a subclass that adds shift, hourly pay, and hours worked, and calculates gross pay.
ShiftSupervisor another subclass that manages workers, validates shift matches, tracks salary,
and awards bonuses for supervising five or more workers.
"""

from enum import Enum
import random


class Employee:
    """Class Employee displays the Employee Name, ID and Benefits"""
    def __init__(self, employee_name, emp_id, benefits=False):
        self.employee_name = employee_name
        self.emp_id = self.validate_id(emp_id)
        self.benefits = benefits

    def validate_id(self, emp_id):
        # Function validates that ID is in range 100 to 999
        try:
            user_id = int(emp_id)
            if 100 <= user_id <= 999:
                emp_id = user_id
            else:
                emp_id = 999
        except (ValueError, TypeError):
            emp_id = 999
        return emp_id

    def __str__(self):
        # Represents Employee Class
        benefits_status = "Benefits" if self.benefits else "No Benefits"
        return f"{self.employee_name} #{self.emp_id} ({benefits_status})"


class Shift(Enum):
    # Enum Class to create Employee shift
    DAY = 1
    SWING = 2
    NIGHT = 3


class ProductionWorker(Employee):
    """ProductionWorker that is child of Employee class and has additional parametes
    for shift, pay rate and worked hours"""
    def __init__(self, employee_name="undefined", emp_id=999, shift=Shift.DAY, pay_rate=0.1,
                 hours_worked=0.0, benefits=False):
        super().__init__(employee_name, emp_id, benefits)
        self.set_shift(shift)
        self.set_pay_rate(pay_rate)
        self.set_hours_worked(hours_worked)


    #  Accessors(getters)==================================================
    def get_shift(self):
        return self._shift

    def get_pay_rate(self):
        return self._pay_rate

    def get_hours_worked(self):
        return self._hours_worked

    #  Mutators(setters)==================================================
    def set_shift(self, shift):
        if isinstance(shift, Shift):
            self._shift = shift
        else:
            self._shift = Shift.DAY
        return self._shift

    def set_pay_rate(self, pay_rate):
        # Function validates the pay rate value should be in range from 1 to 20
        try:
            rate = float(pay_rate)
            if 1 <= rate <= 20:
                self._pay_rate = rate
            else:
                self._pay_rate = 1.0
        except (TypeError, ValueError):
            self._pay_rate = 1.0
        return self._pay_rate

    def set_hours_worked(self, hours_worked):
        # Function set working hours and validate the hours value
        # It should be in range 0 to 40
        try:
            hrs = float(hours_worked)
            if 0 <= hrs <= 40:
                self._hours_worked = hrs
            else:
                self._hours_worked = 0.0
        except (TypeError, ValueError):
            self._hours_worked = 0.0
        return self._hours_worked

    # Gross pay calculation
    def gross_pay(self):
        # Function multiplies hourly pay rate and hours worked and returns the gross pay
        return self._hours_worked * self._pay_rate

    def __str__(self):
        # Represents the ProductionWorker instance
        benefits_status = "Benefits" if self.benefits else "No Benefits"
        return (f"{'*' * 30}\n"
                f"WORKER:\n"
                f"{self.employee_name:<15} | #{self.emp_id} | ({benefits_status})\n"
                f"{'*' * 30}\n"
                f"{'Shift':<15} | {self._shift.name} \n"
                f"{'Pay rate':<15} | ${self._pay_rate} \n"
                f"{'Hours worked':<15} | {self._hours_worked} \n"
                f"{'Gross pay':<15} | ${self.gross_pay()}")


class ShiftSupervisor(Employee):
    """ShiftSupervisor class inherits from Employee class and has
    additional parameters for annual salary, shift, and number of spots in the list of workers"""
    def __init__(self, employee_name="undefined", emp_id=999, annual_salary=50000, shift=Shift.DAY,
                 spots_number=10, benefits=False):
        super().__init__(employee_name, emp_id, benefits)
        self._salary = self.set_salary(annual_salary)
        self._workers = []
        self._max_spots = spots_number
        self.set_shift(shift)

    #  Mutators(setters)==================================================
    def set_salary(self, salary):
        # Function sets and validates the worker salary
        # range: 50000 to 200000
        salary = int(salary)
        try:
            if 50000 <= salary <= 200000:
                salary = salary
            else:
                salary = 50000
        except (TypeError, ValueError):
            salary = 50000
        return salary

    def set_shift(self, shift):
        if isinstance(shift, Shift):
            self._shift = shift
        else:
            self._shift = Shift.DAY
        return self._shift

    #  Accessors(getters)==================================================
    def get_salary(self):
        return self._salary

    def get_shift(self):
        return self._shift

    #  =====================================================================
    def shift_valid(self, worker):
        # Function checks that worker's shift matches supervisor's shift
        return worker.get_shift() == self._shift

    def add_worker(self, worker):
        # Function adds worker to list
        try:
            if not self.shift_valid(worker):
                print(f"Something wrong, Shift needs to be review for {worker.employee_name}")
                return False
            if len(self._workers) >= self._max_spots:
                raise IndexError(f"No more available spots for workers.\n")
            else:
                self._workers.append(worker)
                return True
        except IndexError as e:
            print(f"{worker.employee_name} can not be added: {e}")

    def bonus(self):
        # Functions adds 10,000 to supervisor salary if more than 5 workers
        # and returns a boolean
        if len(self._workers) >= 5:
            self._salary += 10000
            return True
        return False

    def __str__(self):
        info = super().__str__()
        return (f"{'*' * 30}\n"
                f"{'SUPERVISOR':<15} \n"
                f"{'*' * 30}\n"
                f"{info} \n"
                f"{'Salary':<15} | {self._salary} \n"
                f"{'Shift':<15} | {self._shift}"
                f" - manages {len(self._workers)} workers")


# w1 = ProductionWorker()
# w2 = ProductionWorker('Sandy Jones', 874, Shift.DAY, 15.00, 23)
# # > 40:
# w3 = ProductionWorker('Tim Smith', 99877, Shift.SWING, 19.00, 52)
# workers_list = [w1, w2, w3]
#
#
# def main():
#     for employee in workers_list:
#         print(employee)
#
#
# if __name__ == "__main__":
#     main()

def main():
    # Supervisor
    super_1 = ShiftSupervisor()
    super_2 = ShiftSupervisor("Sally", 456, 15000, Shift.SWING, 8, True)
    random_salary = random.randint(50000, 200000)
    super_3 = ShiftSupervisor("John", 132, random_salary, Shift.NIGHT, 5, True)

    # 7 workers to supervisor[0] (5 good, 2 bad)
    workers_1 = [
        ProductionWorker("Alex Kim", 201, Shift.DAY, 15.0, 25, True),
        ProductionWorker("Brooke Lee", 202, Shift.DAY, 19.0, 30, True),
        ProductionWorker("Casey Park", 203, Shift.DAY, 10.0, 20, False),
        ProductionWorker("Drew Chen", 204, Shift.DAY, 13.0, 18, True),
        ProductionWorker("Erin Shah", 205, Shift.DAY, 20.0, 40, True),
        ProductionWorker("Finn Vale", 206, Shift.SWING, 18.0, 22, True),  # wrong shift
        ProductionWorker("Gabe Noor", 207, Shift.NIGHT, 12.0, 35, False)  # wrong shift
        ]
    # Add workers to supper's list
    for worker in workers_1:
        super_1.add_worker(worker)


    # 3 workers to supervisor[1] (none in her shift)
    workers_2 = [ProductionWorker("Henry Cole", 208, Shift.DAY, 16.0, 30, True),
                 ProductionWorker("Isla Moon", 209, Shift.DAY, 19.0, 25, False),
                 ProductionWorker("Jack Long", 210, Shift.DAY, 12.0, 35, True)]
    # Add workers to supper's list
    for worker in workers_2:
        super_2.add_worker(worker)

    # 7 workers to supervisor[2] (6 good, 1 rejected because list full)
    workers_3 = [
        ProductionWorker("Kate Brooks", 301, Shift.NIGHT, 17.0, 20, True),
        ProductionWorker("Liam Evans",  302, Shift.NIGHT, 12.0, 15, True),
        ProductionWorker("Mia Patel",   303, Shift.NIGHT, 10.0, 30, False),
        ProductionWorker("Noah Adams",  304, Shift.NIGHT, 14.0, 38, True),
        ProductionWorker("Olivia King", 305, Shift.NIGHT, 16.0, 40, True),
        ProductionWorker("Parker Ross", 306, Shift.NIGHT, 20.0, 25, True),
        ProductionWorker("Quinn Reed",  307, Shift.SWING, 18.0, 35, False),  # wrong shift
    ]
    # Add workers to supper's list
    for worker in workers_3:
        super_3.add_worker(worker)

    supervisors = [super_1, super_2, super_3]

    for i, spvs in enumerate(supervisors, 1):
        print(f"\n{'=' * 30}")
        print(f"SUPERVISOR {i} REPORT:")
        print(spvs)
        print(f"{'=' * 30}")

        if spvs._workers:
            for worker in spvs._workers:
                print(worker)
        # Check Bonus
        if spvs.bonus():
            print(f"\nYou got a bonus! {spvs.employee_name}'s new salary: ${spvs.get_salary()}")
        else:
            print(f"\nNo bonus for {spvs.employee_name} (has {len(spvs._workers)} workers, less than 5).")


if __name__ == "__main__":
    main()

# ========================================EXAMPLE_OF_RUN======================================================

"""/Users/zultystest/Desktop/pythonProject/ISD/bin/python /Users/zultystest/Desktop/pythonProject/ISD/employee.py 
Something wrong, Shift needs to be review for Finn Vale
Something wrong, Shift needs to be review for Gabe Noor
Something wrong, Shift needs to be review for Henry Cole
Something wrong, Shift needs to be review for Isla Moon
Something wrong, Shift needs to be review for Jack Long
Parker Ross can not be added: No more available spots for workers.

Something wrong, Shift needs to be review for Quinn Reed

==============================
SUPERVISOR 1 REPORT:
******************************
SUPERVISOR      
******************************
undefined #999 (No Benefits) <- 'undefined' it was the requirements for test data
Salary          | 50000 
Shift           | Shift.DAY - manages 5 workers
==============================
******************************
WORKER:
Alex Kim        | #201 | (Benefits)
******************************
Shift           | DAY 
Pay rate        | $15.0 
Hours worked    | 25.0 
Gross pay       | $375.0
******************************
WORKER:
Brooke Lee      | #202 | (Benefits)
******************************
Shift           | DAY 
Pay rate        | $19.0 
Hours worked    | 30.0 
Gross pay       | $570.0
******************************
WORKER:
Casey Park      | #203 | (No Benefits)
******************************
Shift           | DAY 
Pay rate        | $10.0 
Hours worked    | 20.0 
Gross pay       | $200.0
******************************
WORKER:
Drew Chen       | #204 | (Benefits)
******************************
Shift           | DAY 
Pay rate        | $13.0 
Hours worked    | 18.0 
Gross pay       | $234.0
******************************
WORKER:
Erin Shah       | #205 | (Benefits)
******************************
Shift           | DAY 
Pay rate        | $20.0 
Hours worked    | 40.0 
Gross pay       | $800.0

You got a bonus! undefined's new salary: $60000

==============================
SUPERVISOR 2 REPORT:
******************************
SUPERVISOR      
******************************
Sally #456 (Benefits) 
Salary          | 50000 
Shift           | Shift.SWING - manages 0 workers
==============================

No bonus for Sally (has 0 workers, less than 5).

==============================
SUPERVISOR 3 REPORT:
******************************
SUPERVISOR      
******************************
John #132 (Benefits) 
Salary          | 76017 
Shift           | Shift.NIGHT - manages 5 workers
==============================
******************************
WORKER:
Kate Brooks     | #301 | (Benefits)
******************************
Shift           | NIGHT 
Pay rate        | $17.0 
Hours worked    | 20.0 
Gross pay       | $340.0
******************************
WORKER:
Liam Evans      | #302 | (Benefits)
******************************
Shift           | NIGHT 
Pay rate        | $12.0 
Hours worked    | 15.0 
Gross pay       | $180.0
******************************
WORKER:
Mia Patel       | #303 | (No Benefits)
******************************
Shift           | NIGHT 
Pay rate        | $10.0 
Hours worked    | 30.0 
Gross pay       | $300.0
******************************
WORKER:
Noah Adams      | #304 | (Benefits)
******************************
Shift           | NIGHT 
Pay rate        | $14.0 
Hours worked    | 38.0 
Gross pay       | $532.0
******************************
WORKER:
Olivia King     | #305 | (Benefits)
******************************
Shift           | NIGHT 
Pay rate        | $16.0 
Hours worked    | 40.0 
Gross pay       | $640.0

You got a bonus! John's new salary: $86017

Process finished with exit code 0"""
