from user import User

class Administrator(User):
    def _assign_role(self,user,role):
        print(f'Administrator {self.name} is assigning role {role} to user {user.name}')
        