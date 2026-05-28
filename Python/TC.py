def celsius_to_F(tempc):
    tempFara = (9 * tempc) / 5 + 32
    print(f"{tempc} Celsius in Fahrenheit: {tempFara}")

def fahrenheit_to_C(tempf):
    tempC = 5 * (tempf - 32) / 9
    print(f"{tempf} Fahrenheit in Celsius is {tempC}")

def celsius_to_kelvin(tempc):
    tempK = tempc + 273.15
    print(f"{tempc} Celsius in Kelvin is {tempK}")

def main():

    userI = int(input(
        "Choose conversion:\n"
        "1: Celsius to Fahrenheit\n"
        "2: Fahrenheit to Celsius\n"
        "3: Celsius to Kelvin\n"
    ))

    if userI == 1:
        userIn = float(input("Enter Celsius temperature: "))
        celsius_to_F(userIn)

    elif userI == 2:
        userIn = float(input("Enter Fahrenheit temperature: "))
        fahrenheit_to_C(userIn)

    elif userI == 3:
        userIn = float(input("Enter Celsius temperature: "))
        celsius_to_kelvin(userIn)

    else:
        print("Invalid option")

main()


