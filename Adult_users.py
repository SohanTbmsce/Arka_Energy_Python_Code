def get_adult_users(users):
          return [user['name'] for user in users if user['age'] > 18]
n = int(input("enter the number of users:"))
users = []
for i in range(n):
     name = input(f"enter user name {i+1} :")
     age = int(input(f"enter user age {i+1} : ")
     users.append({"name":name,"age":age})
print(get_adult_users(users))