
student = {}


student["name"] = input("Enter your name: ")
student["age"] = int(input("Enter your age: "))
student["city"] = input("Enter your city: ")
student["hobby"] = input("Enter your hobby: ")


print("\nOriginal Dictionary:")
print(student)


student["city"] = input("\nEnter your new city: ")


print("\nUpdated Dictionary:")
print(student)