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
    def to_tuple(self):
        return (self.nome,self.preco,self.setor)