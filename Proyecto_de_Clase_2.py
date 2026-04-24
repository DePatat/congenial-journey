# ===========================================
# Integrantes:
# - Manuel Alejandro Rojas - 2250938
# - David Santiago Uscategui - 2250932
# - José Julián Gamboa - 2250947
# - Juan David Castro - 2250916
# - Maximiliano Osorio - 2250914
# ===========================================

# La libreria time nos permite que hayan pausas entre los mensajes del terminal para que el usuario pueda leerlos antes de que salte el siguiente mensaje o menú
import time

from bigtree import Node, print_tree

# Estructuración del árbol default al momento de ser creado
raiz = Node("Restaurante Genérico")
piso1 = Node("Piso 1", parent = raiz)
piso2 = Node("Piso 2", parent = raiz)

mesa1a = Node("Mesa 1", parent = piso1)
mesa2a = Node("Mesa 2", parent = piso1)
mesa1b = Node("Mesa 1", parent = piso2)
mesa1b = Node("Mesa 2", parent = piso2)

print_tree(raiz)

# Función para buscar un nodo especifico en el árbol
def buscar(nodo,nom):
    if nodo.name==nom:
        return nodo
    else:
        for i in nodo.children:
            encon=buscar(i,nom)
            if encon:
                return encon

while True:
    menu = """
---Menú de Opciones---

1. Vacuidad
2. Cantidad de elementos
3. Imprimir el árbol
4. Ingresar
5. Buscar
6. Salir

Ingrese una opción: """

    # Validación de la opción ingresada
    try:
        opc = int(input(menu))
    except ValueError:
        print("\n Opción invalida, por favor intentelo nuevamente.")
        time.sleep(1.5)
        continue
    
    match opc:
        case 1:
            if Node is None:
                print("\nEl árbol se encuentra vacio")
                time.sleep(1.5)
            else:
                print("\nEl árbol no se encuentra vacio")
                time.sleep(1.5)

        case 2:
            cont=0
            root = None

            if root is None:
                print("El árbol se encuentra vacio.")
                time.sleep(1.5)
            
            else:
                for i in root.descendants:
                    cont+=1
                print(f"\nHay {cont+1} nodos en el árbol")
                time.sleep(1.75)

        case 3:
            print_tree(root)

        case 4:
            a=int(input("\nDigite el nombre del nodo: "))
            root=Node(a)
            cent2=0
            for i in range (0,1):
                a=int(input("\nDigite el nombre del nodo: "))
                Node(a,parent=root)
            root.children
            while cent2!=2:
                print("Desea continuar añadiendo nodos?")
                submenu ="""
                1. Continuar 
                2. Salir:
                Ingrese una opción: """
                opc2 = int(input(sub_menu1))
                if opc2==1:
                    a=int(input("Digite el nombre del nodo: "))
                    nombre=int(input("Digite el padre del nodo: "))
                    padre=buscar(root,nombre)
                    if padre:
                        Node(a,parent=padre)
                    else:
                        print("Padre no encontrado")
                        time.sleep(1.5)
                elif opc2==2:
                    cent2=2
                else:
                    print("Opción invalida")    
                    time.sleep(1.75)

        case 5:
            bus=int(input("Digite el nodo a buscar: "))
            node=buscar(bus)
            if node is None:
                print(f"El nodo {bus} no existe")
                time.sleep(1.5)
            else:
                print(f"El nodo {bus} sí existe")
                time.sleep(1.5)

        case 6:
            print("\nSaliendo del programa...")
            time.sleep(1.25)
            break
            
        case _:
            print("Opción invalida")
            time.sleep(1.5)