#6-m
class User:
    def __init__(self, user, password):
        self.user = user
        self.__password = password

    @property
    def password(self):
        return self.__password
    
    @password.setter
    def password(self, yangi):
        self.__password = yangi
        
u1 = User("Admin", 12345)
print(u1)

res = u1.password
print(res)

u1.password = 54321
print(u1.password)
