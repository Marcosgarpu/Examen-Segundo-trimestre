lista = ["Estudiar Python" = {"titulo": "Estudiar Python", "hecha": False}, 
        "Hacer ejercicio" = {"titulo": "Hacer ejercicio", "hecha": True},
        "Leer 10 páginas" = {"titulo": "Leer 10 páginas", "hecha": False}
        ]

def agregar_tarea(lista, titulo):
    for i in lista:
        if i = "null":
            i = titulo = {"titulo": titulo, "hecha": False}

def marcar_hecha(lista, titulo):
    for i in lista:
        if i = titulo:
            for n in titulo:
                "hecha": True
        else: 
            print("Error: no se ha encontrado la tarea")

def listar_tareas(lista):
    for i in lista:
        print(i)

def contar_pendientes(lista):
    contador = 0
    for i in lista:
        for j in i:
            if "hecha": False:
                contador = contador + 1
    return contador

