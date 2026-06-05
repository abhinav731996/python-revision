# import json

# path = r"advance/07_file_handling/sample.txt"

# def writeFile():
#     dicData = {}

#     dicData["id"] = input("Please enter id: ")
#     dicData["name"] = input("Please enter name: ")

#     with open(path, "w") as file:
#         file.write(json.dumps(dicData, indent=4))

#     print("Success!")


# def readFile():
#     with open(path, "r") as file:
#         content = file.read()
#         print(content)


# while True:
#     print("\n1 for Write")
#     print("2 for Read")
#     print("3 for Exit")

#     option = int(input("Please select any number: "))

#     if option == 1:
#         writeFile()

#     elif option == 2:
#         readFile()

#     elif option == 3:
#         print("Program Closed")
#         break

#     else:
#         print("Please select a valid option")



# import json

# path = r"advance/07_file_handling/sample.json"

# def writeFile():

#     new_data = {
#         "id": input("Please enter id: "),
#         "name": input("Please enter name: ")
#     }

#     try:
#         with open(path, "r") as file:
#             data = json.load(file)
#     except:
#         data = []

#     data.append(new_data)

#     with open(path, "w") as file:
#         json.dump(data, file, indent=4)

#     print("Data Added Successfully!")


# def readFile():

#     try:
#         with open(path, "r") as file:
#             data = json.load(file)

#         for item in data:
#             print(item)

#     except FileNotFoundError:
#         print("No data found!")


path = r"advance/07_file_handling/sample.txt"
path1 = r"advance/07_file_handling/sample1.txt"


def writeFile():
    with open(path, "w") as file:
        file.write("this is new line text\n")

def readFile():
    with open(path, "r") as file:
        content = file.read()
        print(content)

def appendFile():
    with open(path, "a") as file:
        file.write("this file is added by append\n")

def createNewFile():
    with open(path1, "x") as file:
        file.write("this file is new created by x\n")

while True:
    print("\n1 for Write")
    print("2 for Read")
    print("3 for append")
    print("4 for create new file")
    print("5 for Exit")

    option = int(input("Please select any number: "))

    if option == 1:
        writeFile()
        print("\n success!! \n")
    elif option == 2:
        readFile()
        print("\n success!! \n")
    elif option == 3:
        appendFile()
        print("\n success!! \n")
    elif option == 4:
        createNewFile()
        print("\n success!! \n")
    elif option == 5:
        print("exiting")
        break
    else:
        print("please select a valid option")

        