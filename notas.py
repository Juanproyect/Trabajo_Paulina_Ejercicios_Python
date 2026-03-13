notas = []


def registrar_nota():
    nota = float(input("Ingresa la nota: "))
    notas.append(nota)
    print("La nota está registrada correctamente")


def ver_notas():
    if len(notas) == 0:
        print("No hay notas registradas")
    else:
        print("Las notas son:", notas)


def ver_promedio():
    if len(notas) == 0:
        print("No hay notas para calcular promedio")
    else:
        promedio = sum(notas) / len(notas)
        print("El promedio es:", promedio)

def menu():
    while True:
        print("\n--- MENU ---")
        print("1. Registrar nota")
        print("2. Ver notas")
        print("3. Ver promedio")
        print("4. Salir")

        opcion = input("Seleccione una opcion: ")

        if opcion == "1":
            registrar_nota()

        elif opcion == "2":
            ver_notas()

        elif opcion == "3":
            ver_promedio()

        elif opcion == "4":
            print("Saliendo del programa...")
            break

        else:
            print("Opcion invalida")

menu()