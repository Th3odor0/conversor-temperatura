print("1 - Fahrenheit para Celsius")
print("2 - Celsius para Fahrenheit")
print("3 - Celsius para Kelvin")
print("4 - Kelvin para Celsius")
print("5 - Fahrenheit para Kelvin")
print("6 - Kelvin para Fahrenheit")
print("7 - Celsius para Rømer")
print("8 - Rømer para Celsius")
print("9 - Celsius para Newton")
print("10 - Newton para Celsius")
print("11 - Celsius para Delisle")
print("12 - Delisle para Celsius")
print("13 - Celsius para Réaumur")
print("14 - Réaumur para Celsius")
print("15 - Celsius para Rankine")
print("16 - Rankine para Celsius")

# Unidade de entrada e de saída para cada opção
origens = {
    "1": "°F",
    "2": "°C",
    "3": "°C",
    "4": "K",
    "5": "°F",
    "6": "K",
    "7": "°C",
    "8": "°Rø",
    "9": "°C",
    "10": "°N",
    "11": "°C",
    "12": "°De",
    "13": "°C",
    "14": "°Ré",
    "15": "°C",
    "16": "°Ra",
}

destinos = {
    "1": "°C",
    "2": "°F",
    "3": "K",
    "4": "°C",
    "5": "K",
    "6": "°F",
    "7": "°Rø",
    "8": "°C",
    "9": "°N",
    "10": "°C",
    "11": "°De",
    "12": "°C",
    "13": "°Ré",
    "14": "°C",
    "15": "°Ra",
    "16": "°C",
}

opcao = input("Digite de 1 a 16: ").strip()

try:
    # Se digitar algo que não existe no menu, cai no except
    origem = origens[opcao]
except KeyError:
    print("Opção inválida.")
else:
    # Aceita vírgula ou ponto na temperatura
    entrada = input(f"Digite a temperatura em {origem}: ").replace(",", ".")
    try:
        valor = float(entrada)
    except ValueError:
        print("Valor numérico inválido.")
    else:
        # Fórmulas de conversão de cada opção
        resultados = {
            "1": ((valor - 32) * 5) / 9,            # °F -> °C
            "2": (valor * 9) / 5 + 32,              # °C -> °F
            "3": valor + 273.15,                    # °C -> K
            "4": valor - 273.15,                    # K -> °C
            "5": ((valor - 32) * 5) / 9 + 273.15,   # °F -> K
            "6": ((valor - 273.15) * 9) / 5 + 32,   # K -> °F
            "7": (valor * 21) / 40 + 7.5,           # °C -> °Rø
            "8": ((valor - 7.5) * 40) / 21,         # °Rø -> °C
            "9": valor * 0.33,                      # °C -> °N
            "10": valor * (100 / 33),               # °N -> °C
            "11": (100 - valor) * 1.5,              # °C -> °De
            "12": 100 - (valor * 2 / 3),            # °De -> °C
            "13": valor * 0.8,                      # °C -> °Ré
            "14": valor * 1.25,                     # °Ré -> °C
            "15": (valor * 9 / 5) + 491.67,         # °C -> °Ra
            "16": (valor - 491.67) * 5 / 9,         # °Ra -> °C
        }

        print(f"{valor:.2f} {origem} equivale a {resultados[opcao]:.2f} {destinos[opcao]}")