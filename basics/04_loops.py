# for loop ---------------------------------------------------------------------------------------------------------

# for list-------------------------------------------
# list_data = [1,2,3,4,5,6]

# num = int(input("Please enter any number: "))

# for item in list_data:
#     if num in list_data:
#         print("number exists!!")
#         break
#     else:
#         print("number not exists.")
#         break



# for dictionary ------------------------------------------------------------------

disc_data = {
    "id" : 1,
    "name": "Abhinav",
}

for key,value in disc_data.items():
    print(key, "=", value)

# for list-dictionary -------------------------------------------------------------

data = [
    {
        "id":1,
        "name": "abhinav",
     },
     {
         "id":2,
         "name":"sam",
     },
     {
         "id":3,
         "name": "deepak",
     }
]

for details in data:
    for key,value in details.items():
        print(key, "=", value)


# to find individual data in list --------------------------------------------

for details in data:
    for key, value in details.items():
        if value == 2:
            print(details)

for details in data:
    if details["id"] == 3:
        print(details["name"])



# to find data by user input --------------------------------------------------

find_id = int(input("please enter id: "))

for details in data:
    for key,value in details.items():
        if value == find_id:
            print(details)


# number matching ------------------------------------------------------

# number = [1, 2, 3, 4, 5]

# user_num = int(input("Please enter any number: "))

# found = False

# for num in number:
#     if num == user_num:
#         found = True
#         break

# if found:
#     print("Number matched")
# else:
#     print("Number not matched")


# while loop ----------------------------------------------------------------------------------------------------------

# number = [1, 2, 3, 4, 5]

# user_num = int(input("Please enter any number: "))

# index = 0 
# found = 0

# while index < len(number):
#     if number[index] == user_num:
#         found = 1
#         break
#     index +=1

# if found:
#     print("number matched !!")
# else:
#     print("number not matched.")


# while loop repated untill number matched ---------------------------------------

num = [1,2,3,4,5]

while True:
    any_numb = int(input("please enter any number: "))

    index = 0
    found = 0

    while index < len(num):
        if num[index] == any_numb:
            found = 1 
            break
        index +=1
    
    if found:
        print("number matched !!")
        break
    else:
        print("number not matched")