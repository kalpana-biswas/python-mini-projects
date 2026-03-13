print("Python Mini Projects")
print("1. Number Guessing Game")
print("2. Mad Libs Generator")
print("3. Simple Calculator")
print("4. Password Generator")

choice = input("Choose a project (1-4): ")

if choice == "1":
    import number_guessing_game

elif choice == "2":
    import mad_libs_generator

elif choice == "3":
    import simple_calculator

elif choice == "4":
    import password_generator

else:
    print("Invalid choice")