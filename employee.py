from user import User

class Employee(User):
    def view_alerts(self):
        print(f'Employee {self.name} is viewing alerts')
        