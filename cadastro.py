import mysql.connector

# ==============================
# Conexão com o banco
# ==============================
def abrir_conexao():
    try:
        conexao = mysql.connector.connect(
            host="localhost",
            user="root",          # seu usuário do MySQL
            password="",          # sua senha do MySQL
            database="cadastro_usuarios"
        )
        if conexao.is_connected():
            print("Conexão realizada com sucesso!\n")
            return conexao
        else:
            print("Falha na conexão com o banco.")
            return None
    except Exception as erro:
        print(f"Erro: {erro}")
        return None


# ==============================
# Funções do sistema
# ==============================
def cadastrar_usuario(conexao):
    cursor = conexao.cursor()
    nome = input("Digite o nome: ")
    idade = int(input("Digite a idade: "))
    tipo = input("Digite o tipo de deficiência: ")

    sql = "INSERT INTO usuarios (nome, idade, tipo_deficiencia) VALUES (%s, %s, %s)"
    valores = (nome, idade, tipo)
    cursor.execute(sql, valores)
    conexao.commit()
    cursor.close()
    print("Usuário cadastrado com sucesso!\n")


def listar_usuarios(conexao):
    cursor = conexao.cursor()
    cursor.execute("SELECT * FROM usuarios")
    resultados = cursor.fetchall()
    print("\n--- Lista de Usuários ---")
    for usuario in resultados:
        print(f"ID: {usuario[0]} | Nome: {usuario[1]} | Idade: {usuario[2]} | Deficiência: {usuario[3]}")
    print()
    cursor.close()


def buscar_por_deficiencia(conexao):
    cursor = conexao.cursor()
    tipo = input("Digite o tipo de deficiência para buscar: ")
    sql = "SELECT * FROM usuarios WHERE tipo_deficiencia LIKE %s"
    cursor.execute(sql, (f"%{tipo}%",))
    resultados = cursor.fetchall()
    print(f"\n--- Usuários com deficiência '{tipo}' ---")
    for usuario in resultados:
        print(f"ID: {usuario[0]} | Nome: {usuario[1]} | Idade: {usuario[2]} | Deficiência: {usuario[3]}")
    print()
    cursor.close()


# ==============================
# Menu
# ==============================
def menu(conexao):
    while True:
        print("=== MENU ===")
        print("1 - Cadastrar novo usuário")
        print("2 - Listar todos os usuários")
        print("3 - Buscar por tipo de deficiência")
        print("0 - Sair")
        opcao = input("Escolha uma opção: ")

        if opcao == "1":
            cadastrar_usuario(conexao)
        elif opcao == "2":
            listar_usuarios(conexao)
        elif opcao == "3":
            buscar_por_deficiencia(conexao)
        elif opcao == "0":
            print("Saindo do sistema...")
            break
        else:
            print("Opção inválida, tente novamente.\n")


# ==============================
# Programa principal
# ==============================
conexao = abrir_conexao()
if conexao:
    menu(conexao)
    conexao.close()
    print("Conexão encerrada.")
