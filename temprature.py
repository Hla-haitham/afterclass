temperature = int(input("Enter the temperature in °C: "))
if temperature < 10:
    print("It's very cold! Wear a jacket and pullover.")
elif temperature >= 10 and temperature < 20:
    print("It's cool outside. You should wear a sweater.")
elif temperature >= 20 and temperature < 30:
    print("The weather is nice! You can wear light clothes.")
else:
    print("It's hot! Wear very light and soft clothes.")