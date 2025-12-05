#Exercice 1:
n = int(input("enter the products"))
sold_04_12_2025 = []
total = 0
for i in range(n):
    price = float(input(f"entre the price of the product{i+1}"))
    total = sum(sold_04_12_2025)
    print("enter the total cost")

#Exercice 2:
n = int(input(" how meny grade do you want enter"))
grade = []
for i in range (n):
    grade =float(input(f"entre the grade of student{i+1}"))
if grade>= 60:
    print("highest grade") 
else :
    print("lowest grade")

#Exercice 6:
contacts = ["Alice", "Bob", "Charlie", "Anna", "David"]
names_starting_with_A = []
names_starting_with_A.insert()
print("names starting with letter A")

#Exercice 3:
tasks = ["Buy groceries", "Call dentist", "Finish report"]
tasks.append("go to work")
print("go to work")

tasks.remove("call dentist")
print("call dentist")

#Exercice 4:
temperatures =[72, 68, 75, 80, 77, 71, 73]
averge = sum(temperatures)/ len(temperatures)
days_above_averge = 0
for i in temperatures :
    temperatures > days_above_averge
    print(f"averge temperatur{averge}")
    print(f"the days above averge{days_above_averge}")

#Exercice 5:
inventory_quantities = [50, 30, 25, 100, 15] 
the_first_product = 50
unit_sell = 10
the_third_product = 25
unit_buy = 20
inventory_quantities = the_first_product - unit_sell

inventory_quantities = the_third_product + unit_buy

print(f"unit selling {the_first_product}")
print(f"unit buying {the_third_product}")

#Exercice 7 :
movie_ratings = [4.5, 3.8, 5.0, 4.2, 3.5]
average_rating = sum(movie_ratings) / len(movie_ratings)
hight_reted = 0
position_hight_reted = 0
for i in range(0,4):
    hight_reted += 1
    position_hight_reted += 1
    print("hight reted")
    print("position of hight reted")

#Exercice 8:
daily_steps  = [8000, 10500, 6500, 9200, 11000, 7800, 9500]
averge_daily_steos = sum(daily_steps) / len(daily_steps)
total = 0
weekly_steps = []
for i in range(7):
    total = int(input(f"entre the value of {i}daily steps "))
    weekly_steps = total * 7
    print("the averge daily steps")
    print("the total weekly steps")

#Exercice 10:
durations_in_seconds =[180, 240, 195, 210, 165]
total = 0
for i in range(60):
    total = int(input(f"entre the value of{i}duration in minutes and"))
    durations_in_minutes = durations_in_seconds * 60
    print("he total playlist duration in minutes and seconds.")