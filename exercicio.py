import os 
os.system("cls")

def sobArq(a,m):
    sobArquivo = open(a, "w",encoding="utf-8")
    sobArquivo.write(m + "\n")
    sobArquivo.close()

def editArquivo(a,m):
    editArquivo = open(a, "a",encoding="utf-8")
    editArquivo.write(m + "\n")
    editArquivo.close()


def criarArquivo(a,m):
    try:
        criarArquivo =  open(a, "x",encoding="utf-8")
        criarArquivo.write(m + "\n")
        criarArquivo.close()

    except FileExistsError:
        print("Esse arquivo já existe")
    else:
        print("Arquivo criado com sucesso")
    
def exibirArquivo(a):
    try:
        exibirArquivo =  open(a, "r",encoding="utf-8")
        conteudo = exibirArquivo.read()
        print("Conteúdo do arquivo: ")
        print(conteudo)
        exibirArquivo.close()
    except FileNotFoundError: #FileNotFoundError -> não conseguiu encontrar o arquivo
        print("Esse arquivo não foi encontrado.")
    

#----------------------------------------------------------

opcao = 1
nome_arquivo = "meu_arquivo.txt"

while opcao !=0:
    print()
    print("---Menu---")
    print()
    print("1. Nomear arquivo")
    print("2. Sobrescrever arquivo")
    print("3. Editar arquivo")
    print("4. Criar um novo arquivo")
    print("5. Exibir conteúdo do arquivo")
    print("0. Sair")
    
    try:
        opcao = int(input("Digite uma opção do menu: "))
    except ValueError:
        print("Digite apenas números, por favor!")
        continue


    match opcao:
        case 1:
            nome_arquivo = input("Digite o nome do arquivo: ")
            print(f"Arquivo selecionado: {nome_arquivo}")
        case 2:
            msg = input("Digite o conteúdo do arquivo: ")
            sobArq(nome_arquivo, msg)
            print("Arquivo sobrescrito com sucesso!")
        case 3:
            msg = input("Digite o que deseja editar no arquivo: ")
            editArquivo(nome_arquivo, msg)
            print("Arquivo editado com sucesso!")
        case 4:
            nome_arquivo = input("Digite o nome do novo arquivo: ")
            msg = input("Digite o conteúdo do novo arquivo: ")
            criarArquivo(nome_arquivo, msg)
        case 5:
            exibirArquivo(nome_arquivo)
        case 0:
            print("Saindo do programa...")
        case _:
            print("Essa opção não é válida, tente novamente.")

input("Pressione ENTER para continuar")



