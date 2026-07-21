from user import User

class Analyst(User):
    def investigate_incident(self):
        print(f'Analyst {self.name} is investigating an incident')