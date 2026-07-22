from user import User

class Employee(User):
    def view_alerts(self):
        print(f'Employee {self.name} is viewing alerts')
    def __str__(self):
        return f'Employee {self.user_id}, Name: {self.name}, Email: {self.email}'