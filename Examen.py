def agregar_tarea(tareas, titulo):
    for i in tareas:
        if i == "null":
            i = {"titulo": titulo, "hecha": False}
            print("La tarea se ha añadido correctamente")

def marcar_hecha(tareas, titulo):
    for i in tareas:
        for j in i:
            if j == titulo:
                "hecha" == True
            else:
                print("Error: no se ha encontrado la tarea")

def listar_tareas(tareas):
    for i in tareas:
        print(i)

def contar_pendientes(tareas):
    contador = 0
    for i in tareas:
        for j in i:
            if "hecha" == False:
                contador = contador + 1
    return contador

if "__name__" == "__main__":

    lista = [{"titulo": "Estudiar Python", "hecha": False},
    {"titulo": "Hacer ejercicio", "hecha": True},
    {"titulo": "Leer 10 paginas", "hecha": False}]

    # Listar tareas
    listar_tareas(lista)

    # Agregar "Sacar la basura"
    agregar_tarea(lista, "Sacar la basura")

    # Marcar como hecha "Estudiar Python" 
    marcar_hecha(lista, "Estudiar Python")

    # Listar de nuevo
    listar_tareas(lista)