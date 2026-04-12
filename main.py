from setor import Setor
import popular_banco as db
def computar_compra(nome,preco,quantidade):
    valor = preco * quantidade
    db.increment_valor_total(valor)
    print(f'x{quantidade} {nome} adicionados ao seu carrinho no valor de R$ {valor:.2f}\n'
    f'O valor total está em R$ {db.select_valor_total()}')
def func_adicionar():
    while True:
        try:
            id_produto = int(input("Digite o id do produto para adicionar ao carrinho: "))
            nome, preco = db.select_produto(id_produto)
            if nome and preco:
                quantidade = int(input(f"Digite quanto(s) {nome} que você deseja: "))
                if db.existe_produto_carrinho(nome):
                    db.update_produto_carrinho_quantidade(quantidade, nome)
                    computar_compra(nome,preco,quantidade)
                    break
                else:
                    db.insert_produto_carrinho((nome,preco,quantidade))
                    computar_compra(nome,preco,quantidade)
                    break
            else:
                print(f"Produto com {id_produto} não encontrado")
                continue
        except (ValueError, IndexError) as e:
            print(f"Entrada invalida: {e}")
def menu():
    while True:
        print('-'*20 + ' Programa mercado CLI ' + '-'*20)
        escolha = int(input("Escolha uma opção para seguir:\n" \
        "1 - Adicionar produto no carrinho\n" \
        "2 - Sair\n" \
        "3 - Menu carrinho\n>>"))
        match escolha:
            case 1:
                menu_adicionar()
            case 2:
                db.fechar_conexao()
                break
            case 3:
                menu_listar_carrinho()
            case _:
                print("Oção invalida, tente novamente\n")
                continue
def menu_adicionar():
    while True:
        print('-'*20 + ' Menu Adicionar Produto Carrinho ' + '-'*20)
        escolha = int(input("Escolha uma opção para seguir:\n" \
        "1 - Procurar produto na lista\n" \
        "2 - Filtrar lista por (nome, preco ou setor)\n" \
        "3 - Sair\n>>"))
        match escolha:
            case 1:
                db.listar_produtos()
                func_adicionar()
                
            case 2:
                filtro = input("Escolha um filtro para aplicar aos produtos:\n" \
                "(nome, preco ou setor)\n>>")
                match filtro:
                    case 'nome':
                        db.listar_produtos_ordem_alfabetica()
                    case 'preco':
                        try:
                            minimo = float(input("Digite o minimo que o produto deve custar: "))
                            maximo = float(input("Digite o maximo que o produto deve custar: "))
                            ordem = input("Exibir:\n" \
                            "Menor para maior - Digite ASC.\n" \
                            "Maior para menor - Digite DESC\n>>")
                            db.listar_produtos_filtro_preco(minimo,maximo,ordem)
                        except ValueError as e:
                            print(f"Entrada invalida: {e}")
                    case 'setor':
                        for e in Setor:
                            print(f'Setor: {e.value}')
                        setor = input("Digite o nome do setor que deseja filtrar os produtos: ")
                        if Setor(setor):
                            db.listar_produtos_filtro_setor(setor)
                        else:
                            print("Nome de setor invalido, tente novamente.")
                func_adicionar()
            case 3:
                break
            case _:
                print("Oção invalida, tente novamente\n")
                continue
def menu_remover():
    print('-'*20 + ' Menu Remover Produto Carrinho ' + '-'*20)
    id_prod = input("Digite o id do produto que você quer remover do carrinho:\n>>")
    preco, quantidade = db.select_produto_carrinho(id_prod)
    db.decrement_valor_total(preco*quantidade)
    db.delete_produto_carrinho(id_prod)

    print("Produto removido com sucesso...")
    
def menu_listar_carrinho():
    valor = db.select_valor_total()
    print('-'*20 + ' Menu Carrinho ' + '-'*20)
    db.listar_produtos_carrinho()
    print(f"Valor total: R$ {valor:.2f}")
    escolha = int(input("1 - Finalizar compras\n" \
    "2 - Limpar carrinho\n" \
    "3 - Sair\n" \
    "4 - Remover produto por id\n>>"))
    while True:
        match escolha:
            case 1:
                if valor == 0:
                    menu_listar_carrinho()
                    break
                while True:
                    opcao = input("Pagar agora? (s/n)\n>>")
                    match opcao.lower():
                        case 's':
                            print(f"Você finalizou a compra no total de R$ {valor:.2f}")
                            db.limpar_carrinho()
                            db.reset_valor_total()
                            valor = 0
                            break
                        case 'n':
                            break
                        case _:
                            print("Opcao invalida.")
                            continue
            case 2:
                db.limpar_carrinho()
                db.reset_valor_total()
                print("Carrinho limpo com sucesso...")
                break
            case 3:
                break
            case 4:
                menu_remover()
                break
            case _:
                print("Oção invalida, tente novamente\n")
                continue

db.init_tabelas()
menu()