
#
# from turtle import Turtle, Screen
#
# john = Turtle()
# print(john)
# john.shape("turtle")
# john.color("green")
# john.forward(50)
# john.right(90)
# john.forward(50)
# john.right(90)
# john.forward(50)
# john.right(90)
# john.forward(50)
# john.right(90)
#
# my_screen = Screen()
# print(my_screen.canvheight)
# my_screen.exitonclick()

from prettytable import PrettyTable

table = PrettyTable()
# table.field_names = ["Pokemon", "Type", "Weakness"]
# table.add_row(["Pikachu", "Eletric", "Ground"])

table.add_column("Pokemon Name", ["Snorlax", "Pikachu", "Charmander"])
table.add_column("Pokemon Type", ["Normal", "Eletric", "Fire"])
table.add_column("Pokemon Weaknss", ["Fighting", "Ground", "Water"])
table.align = "l"

print(table)

