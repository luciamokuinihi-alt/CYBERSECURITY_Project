from user import User

class Auditor(User):
    def audit_logs(self):
        print(f'Auditor {self.name} is auditing logs')
        