# ============================================
# Personal Introduction Program
# Author: Narendra Ankush Surase
# ============================================

print("=" * 50)
print("WELCOME TO PERSONAL INTRODUCTION PROGRAM")
print("=" * 50)

name = input("Enter your Name: ").strip().title()
age = int(input("Enter your Age: "))
city = input("Enter your City: ").strip().title()
hobby = input("Enter your Favorite Hobby: ").strip().title()
language = input("Enter your Favorite Programming Language: ").strip().title()

print("\n" + "=" * 50)
print("PERSONAL DETAILS")
print("=" * 50)
print("Name      :", name)
print("Age       :", age)
print("City      :", city)
print("Hobby     :", hobby)
print("Language  :", language)

print(f"\nNice to meet you, {name}!")
print("Thank you for using this program.")
print("=" * 50)