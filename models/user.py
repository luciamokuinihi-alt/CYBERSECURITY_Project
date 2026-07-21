class User:
    def __init__(self,user_id,name,email):
        self.user_id=user_id
        self.name=name
        self.email=email
        
    def login(self):
        print(f'{self.name} has logged in with email {self.email}')
    def logout(self):
        print(f'{self.name} has logged out')

    