print("Digite 1 para converter Celsius para Fahrenheit")
print("Digite 2 para converter Fahrenheit para Celsius")

opcao = input("Digite a opção:")

if opcao == "1":
    celsius = float(input("Digite a temperatura em Celsius:"))
    fahrenheit = (celsius * 9) / 5 + 32
    print(f"{celsius: .2f} °C equivale a {fahrenheit: .2f} °F")

elif opcao == "2":
    fahrenheit = float(input("Digite a temperatura em Faherenheit:"))
    celsius = ((fahrenheit - 32)* 5) / 9
    print(f"{fahrenheit: .2f} °F equivale a {celsius: .2} °C")

else:
    print("Opção inválida.")