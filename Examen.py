def agregar_tarea(lista, titulo):
    for i in lista:
        if i == "null":
            i = {"titulo": titulo, "hecha": False}

def marcar_hecha(lista, titulo):
    for i in lista:
        for j in i:
            if j == titulo:
                "hecha" == True
            else:
                print("Error: no se ha encontrado la tarea")

def listar_tareas(lista):
    for i in lista:
        for j in i:
            print(j)

def contar_pendientes(lista):
    contador = 0
    for i in lista:
        for j in i:
            if "hecha" == False:
                contador = contador + 1
    return contador

if "__name__" == "__main__":

    lista = [{"titulo": "Estudiar Python", "hecha": False},
    {"titulo": "Hacer ejercicio", "hecha": True},
    {"titulo": "Leer 10 paginas", "hecha": False}]

    