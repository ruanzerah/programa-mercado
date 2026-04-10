from produto import Produto, from_dict_to_produto
from setor import Setor
import sistema as s

def menu():
    while True:
        print('-'*20 + ' Programa mercado CLI ' + '-'*20)
        escolha = int(input("Escolha uma opção para seguir:\n" \
        "1 - Adicionar produto no carrinho\n" \
        "2 - Remover produto do carrinho\n" \
        "3 - Sair\n" \
        "4 - Listar carrinho\n>>"))
        match escolha:
            case 1:
                menu_adicionar()
            case 2:
                menu_remover()
            case 3:
                break
            case 4:
                menu_listar_carrinho()
            case _:
                print("Oção invalida, tente novamente\n")
                continue
def menu_adicionar():
    global valor_total
    while True:
        print('-'*20 + ' Menu Adicionar Produto Carrinho ' + '-'*20)
        escolha = int(input("Escolha uma opção para seguir:\n" \
        "1 - Procurar produto na lista\n" \
        "2 - Filtrar lista por (nome, preco ou setor)\n" \
        "3 - Sair\n>>"))
        match escolha:
            case 1:
                flag = True
                for i, produto in enumerate(lista_produtos):
                    print(f'Codigo: {i} - Nome: {produto['nome']}')
                codigo = int(input("Digite o codigo do produto para escolher: "))
                produto_escolhido = lista_produtos[codigo]
                quantidade = int(input("Digite a quantidade que você deseja: "))
                for prod in s.meu_carrinho:
                    if prod['nome'] in produto_escolhido['nome']:
                        prod['quantidade'] += quantidade
                        flag = False
                if flag:
                    s.adicionar_produto_carrinho(produto_escolhido, quantidade)
                valor = produto_escolhido['preco'] * quantidade
                valor_total += valor
                print(f' x{quantidade} {produto_escolhido['nome']} adicionados ao seu carrinho no valor de R$ {valor:.2f}\n'
                      f'O valor total está em R$ {valor_total:.2f}')
                print(s.meu_carrinho)
            case 2:
                filtro = input("Escolha um filtro para aplicar aos produtos:\n" \
                "(nome, preco ou setor)\n>>")
                match filtro:
                    case 'nome':
                        filtrados = s.filtrar_nome(lista_produtos)
                        for i, filtrado in enumerate(filtrados):
                            prod = from_dict_to_produto(filtrado)
                            print(f'{i} - {prod}')
                    case 'preco':
                        minimo = float(input("Digite o minimo que o produto deve custar: "))
                        maximo = float(input("Digite o maximo que o produto deve custar: "))
                        reverse = bool(input("Exibir:\n" \
                        "Menor para maior - Pressione o botao Enter.\n" \
                        "Maior para menor - Digite qualquer coisa.\n>>"))
                        filtrados = s.filtrar_preco(lista_produtos, minimo, maximo, reverse)
                        for i, filtrado in enumerate(filtrados):
                            prod = from_dict_to_produto(filtrado)
                            print(f'{i} - {prod}')
                    case 'setor':
                        for e in Setor:
                            print(f'Setor: {e.value}')
                        setor = input("Digite o nome do setor que deseja filtrar os produtos: ")
                        if Setor(setor):
                            filtrados = s.filtrar_setor(lista_produtos, setor)
                            for i, filtrado in enumerate(filtrados):
                                prod = from_dict_to_produto(filtrado)
                                print(f'{i} - {prod}')
                        else:
                            print("Nome de setor invalido, tente novamente.")
            case 3:
                break
def menu_remover():
    print('-'*20 + ' Menu Remover Produto Carrinho ' + '-'*20)
    flag = True
    nome_prod = input("Digite o nome do produto que você quer remover do carrinho:\n>>")
    for i,p in enumerate(s.meu_carrinho):
        if str(p['nome']).lower() == nome_prod.lower():
            s.meu_carrinho.pop(i)
            print(f'{nome_prod} foi removido do carrinho.')
            flag = False
    if flag:
        print(f'O produto com nome {nome_prod} não foi encontrado no carrinho.')
def menu_listar_carrinho():
    print('-'*20 + ' Menu Listar Produtos Carrinho ' + '-'*20)
    if s.meu_carrinho:
        for p in s.meu_carrinho:
            prod_real = f'| Nome: {p['nome']}, Preço: {p['preco']}, Quantidade: {p['quantidade']} |'
            print(prod_real)
        print(f'Valor total a pagar: R$ {valor_total:.2f}')
    else:
        print('Seu carrinho está vazio.')



meu_produto1 = Produto("Chocolate",10.3,Setor.DOCES)
meu_produto2 = Produto("Papel higienico",2.19,Setor.HIGIENE)
meu_produto3 = Produto("Picanha do Lula",99.9,Setor.ACOUGUE_PEIXARIA)
meu_produto4 = Produto("Abobora do Lula",19.9,Setor.HORTIFRUTI)

lista_produtos = [meu_produto1.to_dict(),meu_produto2.to_dict(),meu_produto3.to_dict(),meu_produto4.to_dict()]
valor_total = 0
menu()