# Python Datatypes & variables 

# 1. numaric:- integer, float, complex
# 2. dictionary
# 3. boolen
# 4. set
# 5. sequence:- string, list, tuple


# 1. Numaric(integer (whole number i.e.+ve & -ve both))----------------------------------------------

num1 = 5
print(num1, "is the type of ", type(num1))


# 1. Numaric(float (decimal values(3.14, -0.5, 2.39))----------------------------------------------

num2 = 2.55
print(num2, "is the type of ", type(num2))


# 1. Numaric(complex (1+2x, -3j)--------------------------------------------------------------------

num3 = 1+2j
print(num3, "is the type of", type(num3))


# 2. Dictionary (collection of key & value pairs)--------------------------------------------------
import json

capital_city = {
    "nepal" : "katmandu",
    "itely" : "rome",
    "england" : "london"
}


print(capital_city)

# to get all the keys & values
print(capital_city.keys())

print(capital_city.values())

# to get perticular value of a key
print(capital_city["itely"])

# to see in json format
print(json.dumps(capital_city, indent = 4))

# to add data in existing dictionary
capital_city["india"] = "delhi"

print(capital_city)
print(json.dumps(capital_city, indent = 4))

capital_city.pop("itely")
print(capital_city)




# 3. Boolen (true/false)------------------------------------------------------------------------

result1 = (10==10)
print(result1)

result2 = (5>10)
print(result2)


# 4. set (unique items, unorderd)-----------------------------------------------------------------------

mix_set = {"hello", 20, "a", 101, -4, 0}
print(mix_set)

data = {1,3,4,6}
mix_set.update("abhinav")
print(mix_set)

mix_set.update(data)
print(mix_set)

# to work in empty dictonary --------
first = int(input("please enter 1st number: "))
second = int(input("please enter 2nd number: "))

data = {}

data["firstNum"] = first
data["secondNum"] = second
data["sum"] = first + second

print(data)
print(json.dumps(data, indent=4))


# 5. sequeence (list (ordered, changeable, allow dublicate))--------------------------------------------

my_list = ["apple", "banana", "cherry", 2,4,1]

print(my_list)
print(my_list[0])
print(my_list[1])
# print(my_list[6])         #error out of range 

my_list[1] = "mango"
print(my_list)


# to remove dublecate values from list ------------------
dub_data = ["one", 2, "three", 4, "five", 2]
dub_data1 = ["one", "three", "five", "three"]

print(set(dub_data))
print(set(dub_data1))

dub_data1.sort(reverse=True)
print(dub_data1)

# acending/decending order------------------------------

dec_ord = [3,6,4,1,8,2,9]

dec_ord.sort(reverse=True)
print(dec_ord)


# append list in dictionary ---------------------------
apd_data = {}
apd_list = []

apd_data["id"] = 101
apd_data['name'] = "abhinav"

apd_list.append(apd_data)
print(apd_list)
# apd_data.append(apd_list)
# print(apd_data)            # 'dict' object has no attribute 'append'


# how to auto fill number ---------------------------

number = input("enter you number: ")
print(number.zfill(10))


# 5. sequeence (tuple (ordered, can't change, allow dublicate))--------------------------------------------

my_tuple = ("apple", "banana", "cherry")

print(my_tuple)


# 5. sequeence (string (ordered, can't change))--------------------------------------------
my_str = "hello"

print(my_str)
print(my_str[3])
print(len(my_str))

