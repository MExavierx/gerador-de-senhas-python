import random 
import string 

def gerar_senha(): 

    print("\n=== GERADOR DE SENHAS ===")
    
    tamanho = int(input("Tamanho da senha desejada:\n(número de caracteres que você quer que sua senha tenha) "))
    usar_numeros = input("Incluir números?(S/N): ")
    usar_simbolos = input("Incluir símbolos?(S/N): ")


    caracteres = string.ascii_letters

    if usar_numeros.lower().strip() == "s":
        caracteres += string.digits 

    if usar_simbolos.lower().strip() == "s":
        caracteres += string.punctuation

    senha = "".join(random.choice(caracteres) for _ in range(tamanho))

    print("\nSenha gerada: ", senha)
    print("=== 🔑Gerada com sucesso🔑 ===")

while True: 
        print("\n====== MENU ====== ")
        print("1 - Gerar nova senha🔑")
        print("2 - Sair")


        opcao = input("Escolha uma opção: ")
    
        if opcao == "1":
            gerar_senha() 
        elif opcao == "2":
            print("Programa encerrado.")
            break
        else:
            print("Opção inválida. Tente novamente.")