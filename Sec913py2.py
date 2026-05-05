
products=[
    {"name":"Laptop","price":70000},
    {"name":"mobile","price":30000},
    {"name":"tablet","price":50000},
    {"name":"TV","price":40000}
]

min_price=int(input("enter the min price :"))
max_price=int(input("enter the max price :"))

#filtered products
filtered = [p for p in products if min_price <= p["price"] <= max_price]

#sort by price
sorted_products = sorted(filtered, key=lambda x: x["price"])

for p in sorted_products:
    print(p["name"], "-",p["price"])

#user_input = input("Enter Register nunmber: ")
#print(user_input)
#print("Type of input:", type(user_input))

#if user_input.isdigit():
 #   print("You entered a number.")
#else:
 #       print("You entered a string.")

    

#print("Charaters in your input:")
#idx = 0
#for char in user_input:
 #   idx = idx + 1
  #  print(idx,") ",char)


   #fruits = ["apple", "banana", "cherry"]

  # for fruit in fruits:
   # print(fruit) 

#for idx in range(1, 10, 1):
 #   product = 5 * idx
  #  print("5 x", idx, "=", product)


# for i in range(3):
#     for j in range(3):
#         print(i," : ", j)
#     print("************************")

# count=0
# for i in range(3):
#      for j in range(3):
#         for k in range(3):
#             print(i,":",j,":",k)
#             print("************************")
#             count = count + 1
#             print("Count :" , count)

# for i in range(15):
#    print(i)
#    if i == 2:
#       continue

marks = 75

# if marks >= 90:
#     print("Grade: A")
# elif marks >= 60:
#     print("Grade: B")   
# else:
#     print("Grade: C")

# v1 = 1200
# v2 = 12.23
# v3 = "elang"
# v4 = True
# v5 = "true"
# v6 = []

# print(type(v1))
# print(type(v2))
# print(type(v3))
# print(type(v4))
# print(type(v5))
# print(type(v6))