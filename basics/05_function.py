# functions -----------------------------------------------------------------------------------------------------------

def greet():
    print("hello world")

greet()


# get user input by function --------------------------------------------

# def userName():
#     name = input("enter your name: ")
#     return name

# print("the username is",userName())



# sum of two numbers ---------------------------------------------------

# def sum():
#     num1 = int(input("please enter 1st number: "))
#     num2 = int(input("please enter 2nd number: "))

#     return num1 + num2

# print("the sum of two number =", sum())



# set username & password------------------------------------------------

user_name = input("Please enter username: ")
password = input("Please enter password: ")

def dashboard(name):
    print(f"Welcome {name}")

def get_dashboard():
    return {
        "user_name": "abhi@gmail.com",
        "password": "abhi123",
        "name": "abhinav",
    }

data = get_dashboard()

uname = data["user_name"]
passwd = data["password"]

if user_name == uname and password == passwd:
    dashboard(data["name"])
else:
    print("Invalid credentials!!")