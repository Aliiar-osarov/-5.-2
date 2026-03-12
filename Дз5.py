
class User:
    users_count = 0
    def __init__(self, username, email, age):
        if age < 18:
            raise ValueError("User must be 18 or older")
        self.username = username
        self.email = email
        self.age = age
        User.users_count += 1
    def get_info(self):
        return f"User: {self.username}, Email: {self.email}, Age: {self.age}"
    
    @classmethod
    def get_users_count(cls):
        return cls.users_count
    
    @staticmethod
    def is_valid_age(age):
        return age >= 18
    18
    
    def __str__(self):
        return f"User({self.username})"
    

try:
    user1 = User("beksultan", "test@mail.com", 20)
    user2 = User("alex", "alex@mail.com", 17)
except ValueError as e:
    print(e)
print(user1.get_info())
print(User.get_users_count())
print(User.is_valid_age(17))
print(user1)

