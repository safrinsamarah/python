class UserProfile:

    def __init__(self,name,age,city = "unknown"):
        self.name = name
        self.age = age
        self.city = city
        self.username = name.lower() + str(age)
    
    def show_profile(self):
        print(f"@{self.username}: {self.name}, {self.age}, from {self.city}")

    def move_to(self, new_city):
        self.city = new_city
        print(f"{self.name} moved to {self.city}")

user1 = UserProfile("Harisha", 14, "Dhaka")
user1.show_profile()

user2 = UserProfile("Maliha", 15, "Balughat")
user2.show_profile()

user3 = UserProfile("Deeba", 45)
user3.show_profile()
user3.move_to("Sylhet")
user3.show_profile()

