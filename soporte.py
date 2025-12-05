class Disco:
    def __init__(self, tit, aut, gen, can, pre):
        self.titulo = tit
        self.autor = aut
        self.genero = gen
        self.cantidad = can
        self.precio = pre

    def __str__(self):
        cad = 'Título: {:<30} | Autor: {:<30} |  Género: {:<12} |  Cantidad: {:<12} |  Precio: {:<10}'
        return cad.format(self.titulo, self.autor, self.genero, self.cantidad, self.precio)
