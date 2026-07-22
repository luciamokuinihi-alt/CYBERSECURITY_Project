from user import User

class Analyst(User):
    def investigate_incident(self):
        print(f'Analyst {self.name} is investigating an incident')
    def __str__(self):
        return f'Analyst {self.user_id}, Name: {self.name}, Email: {self.email}'