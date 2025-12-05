import random,pickle,os.path
from soporte import *


def validar():
    n = int(input('Ingrese la cantidad de discos a cargar (mayor a cero): '))
    while n <= 0:
        n = int(input('Error... Se pidió mayor a cero... Ingrese nuevamente la cantidad (mayor a cero): '))
    return n


def add_in_order(vec, d):
    n = len(vec)
    izq = 0
    der = n - 1
    while izq <= der:
        c = (izq + der) // 2
        if d.autor == vec[c].autor:
            pos = c
            break
        elif d.autor < vec[c].autor:
            der = c - 1
        else:
            izq = c + 1

    if izq > der:
        pos = izq

    vec[pos:pos] = [d]


def cargar_arreglo():
    titulos = ("I Robot", "The Wall", "Pyramid", "The Final Cut", "Face Value", "Invisible Touch", "For Ever Young")
    autores = ("The Alan Parsons Project", "Pink Floyd", "Phil Collins", "Genesis", "Alphaville")
    vec = []
    n = validar()
    for i in range(n):
        tit = random.choice(titulos) + " " + str(i)
        aut = random.choice(autores)
        gen = random.randint(1, 25)
        can = random.randint(0, 100)
        pre = round(random.uniform(0, 40000), 2)

        d = Disco(tit, aut, gen, can, pre)
        add_in_order(vec, d)
    return vec


def mostrar_arreglo(vec):
    print('Listado completo de discos')
    for d in vec:
        print(d)


def buscar(v,t):
    for i in range(len(v)):
        if v[i].titulo == t:
            return i
    else:
        print("El titulo no existe.")
        return





    

def op_4(v):
    n = [0] * 25
    for i in range(len(v)):
        genero = v[i].genero
        if 1<= genero <= 25:
            n[genero -1] += v[i].cantidad
    return n


def promedio_fd(vec):
    ac_pre = 0
    for i in range(len(vec)):
        ac_pre += vec[i].precio
    return ac_pre / len(vec)


def crear_fd(vec,fd):
    prom = promedio_fd(vec)
    m = open(fd, 'wb')
    for disco in vec:
        if disco.precio < prom:
            pickle.dump(disco, fd)
    m.close()



def mostrar_fd(fd):
    if os.path.exists(fd):
        tam = os.path.getsize(fd)
        m = open(fd, 'rb')
        while m.tell() < tam:
            reg = pickle.load(m)
            print(reg)
        m.close()
    else:
        print("El archivo no existe")

def prom(total,cantidad):
    promedio = 0
    if total > 0:
        promedio = (total//cantidad)
    return promedio


def mostrar_dist_cero(ac):
    for i in range(len(ac)):
        if ac[i] != 0:
            print(ac[i])



def principal():
    vec = []
    fd = "discos.dat"

    opcion = -1
    while opcion != 7:
        print('----------------------- Menú de opciones - Discos en Catálogo -------------------------')
        print('1. Cargar arreglo (ordenado por autor)')
        print('2. Mostrar arreglo completo')
        print('3. Buscar por título')
        print('4. Acumulación por género')
        print('5. Generar archivo con condición de filtro')
        print('6. Mostrar archivo (incluir conteo al final)')
        print('7. Salir')
        print('--------------------------------------------------------------------------------------------')
        opcion = int(input('Ingrese número de opción: '))

        if opcion == 1:
            vec = cargar_arreglo()
            print("Carga finalizada - Arreglo generado")
            print()

        elif opcion == 2:
            if not vec:
                print('El arreglo no ha sido cargado todavía..')
            else:
                mostrar_arreglo(vec)
                print()

        elif opcion == 3:
            """Determinar si existe en el arreglo un objeto cuyo título sea igual a t (cargar t por teclado, sin
                exigencia de validación). Si existe, muestre sus datos originales completos y luego modifique el 
                contenido del campo monto de forma que se reemplace por un nuevo monto igual al monto anterior menos 
                un 10%, y muestre luego el objeto modificado. Si el objeto buscado no existe, informe con un mensaje. 
                La búsqueda debe detenerse al encontrar el primer objeto que cumpla el criterio de busqueda pedido. s  """
            if not vec:
                print('El arreglo no ha sido cargado todavía...')
            else:
                t = input("Ingrese el  titulo:")
                res = buscar(vec,t)
                if res is not None:
                    print(vec[res]) #printeo lo que encontre
                    vec[res].precio -= vec[res].precio * 0.1  #PRECIO QUE TIENE - %10
                    print(vec[res]) #printeo modificado 
                else:
                    print(f"No se encontro ningun registro con titulo: {t}")
                

        elif opcion == 4:
            """Determinar la cantidad acumulada de copias que existen para cada género musical posible (25
                acumuladores: uno para el género 1, otro el género 2, etc.). Mostrar solo los acumuladores cuyo 
                valor sea mayor a un valor 0."""
            if not vec:
                print('El arreglo no ha sido cargado todavía..')
            else:
                ac = op_4(vec)
                mostrar_dist_cero(ac)

                

        elif opcion == 5:
            if not vec:
                print('El arreglo no ha sido cargado todavía..')
            else:
                crear_fd(vec,fd)

        elif opcion == 6:
            # TAREA del estudiante...
                mostrar_fd(fd)
        


if __name__ == '__main__':
    principal()
