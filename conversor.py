print("1 - Fahrenheit para Celsius")
print("2 - Celsius para Fahrenheit")
print("3 - Celsius para Kelvin")
print("4 - Kelvin para Celsius")
print("5 - Fahrenheit para Kelvin")
print("6 - Kelvin para Fahrenheit")

origens = {"1": "°F", "2": "°C", "3": "°C", "4": "K", "5": "°F", "6": "K"}
destinos = {"1": "°C", "2": "°F", "3": "K", "4": "°C", "5": "K", "6": "°F"}

opcao = input("Digite de 1 a 6: ")

try:
    origem = origens[opcao]
except KeyError:
    print("Opção inválida.")
else:
    valor = float(input(f"Digite a temperatura em {origem}: "))

    resultados = {
        "1": ((valor - 32) * 5) / 9,
        "2": (valor * 9) / 5 + 32,
        "3": valor + 273.15,
        "4": valor - 273.15,
        "5": ((valor - 32) * 5) / 9 + 273.15,
        "6": ((valor - 273.15) * 9) / 5 + 32,
    }

    print(f"{valor:.2f} {origem} equivale a {resultados[opcao]:.2f} {destinos[opcao]}")