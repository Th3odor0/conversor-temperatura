print("Qual conversão você deseja realizar?")
print("1 - Fahrenheit para Celsius")
print("2 - Celsius para Fahrenheit")
print("3 - Celsius para Kelvin")
print("4 - Kelvin para Celsius")

opcao = input("Digite 1, 2, 3 ou 4: ")

if opcao == "1":
    fahrenheit = float(input("Digite a temperatura em Fahrenheit: "))
    celsius = ((fahrenheit - 32) * 5) / 9
    print(f"{fahrenheit:.2f} °F equivale a {celsius:.2f} °C")
elif opcao == "2":
    celsius = float(input("Digite a temperatura em Celsius: "))
    fahrenheit = (celsius * 9) / 5 + 32
    print(f"{celsius:.2f} °C equivale a {fahrenheit:.2f} °F")
elif opcao == "3":
    celsius = float(input("Digite a temperatura em Celsius: "))
    kelvin = celsius + 273.15
    print(f"{celsius:.2f} °C equivale a {kelvin:.2f} K")
elif opcao == "4":
    kelvin = float(input("Digite a temperatura em Kelvin: "))
    celsius = kelvin - 273.15
    print(f"{kelvin:.2f} K equivale a {celsius:.2f} °C")
else:
    print("Opção inválida.")