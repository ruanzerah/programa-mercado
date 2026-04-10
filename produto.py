from setor import Setor
class Produto:
    def __init__(self, nome: str, preco: float, setor: Setor):
        self.nome = nome
        self.preco = preco
        self.setor = setor.value

    def __str__(self) -> str:
        return f'| Nome: {self.nome} | Preço: R$ {self.preco:.2f} | Setor: {self.setor} |'
    def to_dict(self):
        return {'nome': self.nome,
                'preco': self.preco,
                'setor': self.setor}
    

def from_dict_to_produto(produto_dict):
    try:
        return Produto(produto_dict['nome'],produto_dict['preco'],Setor(produto_dict['setor']))
    except KeyError as e:
        print(e)
        return None