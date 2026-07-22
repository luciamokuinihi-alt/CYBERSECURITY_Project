from user import User

class Guest(User):
    def view_public_info(self):
        print(f'Guest {self.name} is viewing public information')
    def __str__(self):
        return f'Guest: {self.user_id}, Name: {self.name}, Email: {self.email}'
        