from prettytable import PrettyTable

# Initialize the PrettyTable object
table = PrettyTable()

# Add columns with Pokemon data
table.add_column("Pokemon Name", ["Snorlax", "Pikachu", "Charmander"])
table.add_column("Pokemon Type", ["Normal", "Eletric", "Fire"])
table.add_column("Pokemon Weaknss", ["Fighting", "Ground", "Water"])

# Align the table text to the left for better readability
table.align = "l"

# Print the formatted table to the console
print(table)
