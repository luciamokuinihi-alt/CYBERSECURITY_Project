from user import User

class Auditor(User):
    def audit_logs(self):
        print(f'Auditor {self.name} is auditing logs')
    def __str__(self):
        return f'Auditor: {self.user_id}, Name: {self.name}, Email: {self.email}'