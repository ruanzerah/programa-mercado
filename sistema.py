def adicionar_produto_carrinho(produto, quantidade):
    produto.update({'quantidade': quantidade})
    meu_carrinho.append(produto)

def remover_produto_carrinho(nome_produto_key):
    try:
        for idx, item in enumerate(meu_carrinho):
            if item['nome'] == nome_produto_key:
                meu_carrinho.pop(idx)
    except KeyError as e:
        print(e)

def filtrar_nome(produtos):
    nomes_ordem_alfabetica = sorted([d for d in produtos],key=lambda x: x['nome'])
    return nomes_ordem_alfabetica

def filtrar_preco(produtos,minimo, maximo, reverse):
    filtrados = [d for d in produtos if minimo < d['preco'] < maximo]
    ordena_preco = sorted(filtrados,key=lambda x: x['preco'], reverse=reverse)
    return ordena_preco

def filtrar_setor(produtos, nome_setor):
    filtro_setor = sorted([d for d in produtos if d['setor'] == nome_setor])
    return filtro_setor

meu_carrinho = []