import os 

lista_carros = {
    "0": {"veiculo": "Volkswagen Gol", "preco": 120},
    "1": {"veiculo": "Toyota Corolla", "preco": 180},
    "2": {"veiculo": "Fiat Uno", "preco": 90},
    "3": {"veiculo": "Honda Civic", "preco": 200},
    "4": {"veiculo": "Chevrolet Onix", "preco": 130},
    "5": {"veiculo": "Ford EcoSport", "preco": 170},
    "6": {"veiculo": "Renault Kwid", "preco": 80},
    "7": {"veiculo": "Jeep Renegade", "preco": 210},
}

def mostrar_carros_formatados(dicionario_carros):
    for codigo, info in sorted(dicionario_carros.items()):
        nome = info.get("veiculo", "Desconhecido")
        preco = info.get("preco", "N/A")
        print(f"[{codigo}] {nome} - R$ {preco}/dia")

while True:
    os.system("cls")
    print("====================================")
    print("Seja bem vindo a Locadora de Carros! ")
    print("====================================")
    print("O que deseja fazer? ")
    print("0 - Mostrar opções de carros | 1 - Alugar um carro | 2 - Devolver um carro")

    opcao_menu = input()
    os.system("cls")
    
    if opcao_menu == "0":
        mostrar_carros_formatados(lista_carros)

    elif opcao_menu == "1":
        for key, value in sorted(lista_carros.items()):
            print(f"[{key}] {value}")

        escolha = input("Escolha o número do carro: ")
        dias_sel = input("Escolha quantos dias deseja alugar: ")
        os.system("cls")

        if escolha in lista_carros:
            veiculo = lista_carros[escolha]["veiculo"]
            dias = int(dias_sel)
            preco_carro = lista_carros[escolha]["preco"]
            preco_carro2 = int(preco_carro)
            print("Você escolheu o veículo {} por {} dias.".format(veiculo, dias))
            calculo_dias = dias * preco_carro2
            print(f"O aluguel totaliza R$ {calculo_dias},00. Deseja alugar?")
            print("Sim [S] / Não [N]")
            alugar_sn = input()
            if alugar_sn == "S":
                print("Parabéns, você alugou o {} por {} dias.".format(veiculo, dias))
                removido_veic = {}
                removidos = lista_carros.pop(escolha, None)
                if removidos is not None:
                    removido_veic[escolha] = removidos

    elif opcao_menu == "2":
        print("Carros removidos: ")
        for key, info in removido_veic.items():
            print(f"[{key}] {info['veiculo']} / R$ {info['preco']},00")
        carros_devol = input("Informe o número do veículo que deseja devolver: ")  
        carros_paradevolver = removido_veic.pop(carros_devol)
        lista_carros[carros_devol] = carros_paradevolver
        print("Carro {} devolvido com sucesso!". format(carros_devol))

    print(" ")
    print("Deseja continuar ou sair? (C/S) ")
    continuar_menuinicial = input()
    if continuar_menuinicial != "C":
        break
print("Obrigado!")