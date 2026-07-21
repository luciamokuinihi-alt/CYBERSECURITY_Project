from user import User

class Guest(User):
    def view_public_info(self):
        print(f'Guest {self.name} is viewing public information')

        