"""Display table in  ASCII table format"""
from prettytable import PrettyTable
table=PrettyTable()
print(table)
table.add_column("Pokemon name",["Pikachu","Squirtle","Charmender"])
table.add_column("Type",["Electric","water","Fire"])
print(table)
table.align="l"
print(table)
