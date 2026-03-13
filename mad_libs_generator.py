print("Welcome to Mad Libs Game!")

name = input("Enter a name:")
place = input("Enter a place:")
animal = input("Enter a animal:")
verb = input("Enter a verb:")

story = f"""
One day {name} went to {place}.
Suddenly, a {animal} appeared and started to {verb}.
It was a very funny day!
""" # f before the string means to formatted string and it allow us to insert variables inside {}.
print(story)
# This prints the final funny story.