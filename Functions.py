# Function to find area of circle
def area_of_circle(pi, radius):
    area = pi * radius ** 2
    return area

# Function to find total money due
def total_due(money, taxRate):
    total = money + (money * taxRate / 100)
    return total

# Function to convert Farenheit to Celcius
def farenheit_to_celsius(fahrenheit):
    celsius = (fahrenheit - 32) * 5/9
    return celsius

#------------------------------------------------------------------#
# Area Of Circle

radius = float(input("Enter the radius of the circle: "))
print("The area of the circle is: ", round(area_of_circle(3.1416, radius), 2))

#------------------------------------------------------------------#
# Taxes
money = float(input("Enter the amount of money: "))
taxRate = float(input("Enter the tax rate: "))
#taxRate = taxRate / 100

print("The total due is: ", total_due(money, taxRate))

#Temperature
#------------------------------------------------------------------#
Farenheit = float(input("Enter the temperature Farenheit: "))
print("The temperature in celcius is: ", farenheit_to_celsius(Farenheit))