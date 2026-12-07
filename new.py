# unread_messages = 0
# age = 25
# cart_total = 45
# tickets_left = 8

# print(f"has unread messages: {unread_messages > 0}")
# print(f"old enough to rent a car: {age >= 18}")
# print(f"under $50 free shipping minimum: {cart_total <= 50}")
# print(f"sold out: {tickets_left <= 2}")

# print("Welcome to your student portal!")

# print("Please enter your details below:")

# score= int(input("Enter your score: "))
# print(type(score))
# if score >= 60:
#     print("Congratulations! You have passed the exam.")
# else:
#     print("Sorry, you have failed the exam. Better luck next time!")

# if, elif, else statements... if you use just if for more than one condition, the program will check
# as many coditions that are true and execute them.. but elif only runs if the condition above it is
# false.

signal = 2

# if signal == 0:
#     print("50% off, sorry about the Wi-Fi!")
# elif signal <= 2:
#     print("25% off")
# elif signal <= 4:
#     print("10% off")
# else:
#     print("full bar,No discount!")





# strings methods
# recipe = "chicken tikka masala"
# header = recipe.upper()

# search = "PASTA CARBONARA"
# print(search.lower())

# chef = "grace smith"
# print(chef.title())

# print("50%".strip('%'))

# recipe = "     tiramisu    "
# print(recipe.strip())


promo_code = "spring25"
full_name = "jamie rivera"
email = "  Jamie@Example.COM"
display_name = "  the ROCK  "


new_promo_code = promo_code.upper()
new_full_name = full_name.title()
new_email = email.strip().lower()
new_display_name = display_name.strip().title()


print(new_promo_code)
print(new_full_name)
print(new_email)
print(new_display_name)