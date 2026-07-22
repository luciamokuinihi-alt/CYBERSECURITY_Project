from user import User

class Administrator(User):
    def _assign_role(self,user,role):
        print(f'Administrator {self.name} is assigning role {role} to user {user.name}')
    def __str__(self):
        return f'Administrator {self.user_id}, Name: {self.name}, Email: {self.email}'