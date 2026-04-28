import csv
import os

# Verificamos la ruta actual
print("Ruta actual:", os.getcwd())

def cargar_dataset(ruta):
    try:
        with open(ruta, newline='', encoding='latin-1') as archivo:  # Cambiamos a latin-1 para que se pueda leer el dataset
            return list(csv.DictReader(archivo))
    except FileNotFoundError:
        print(f"Error: No se encontró el archivo '{ruta}' en la ruta actual.")
        print("Asegúrate de que el archivo CSV esté en la misma carpeta que el script.")
        exit()
    except UnicodeDecodeError:
        print(f"Error: No se pudo leer el archivo '{ruta}' con la codificación 'latin-1'.")
        print("Verifica la codificación del archivo.")
        exit()

# Obtenemos la lista de géneros únicos
def obtener_generos(juegos):
    generos = set()
    for juego in juegos:
        generos_juego = juego['Genero'].split('|')  # Separamos los géneros
        generos.update(generos_juego)  # Agregamos los géneros al conjunto
    return sorted(generos)

# Filtramos juegos por género
def filtrar_por_genero(juegos, genero):
    return [juego for juego in juegos if genero in juego['Genero'].split('|')]

# Recomendamos juegos basados en un género específico
def recomendar_juegos(juegos, genero):
    return [juego for juego in juegos if genero in juego['Genero'].split('|')]

# Función principal
def main():
    ruta_dataset = r"videojuegos_xbox.csv"
    juegos = cargar_dataset(ruta_dataset)
    
    # Obtenemos la lista de géneros únicos
    generos = obtener_generos(juegos)
    
    while True:  # Bucle principal para permitir repetir el proceso
        # Diccionario para contar cuántas veces se ha seleccionado cada género
        selecciones = {genero: 0 for genero in generos}
        
        # Bucle para seleccionar géneros 3 veces
        while True:
            print("\nGéneros disponibles:")
            for i, genero in enumerate(generos):
                print(f"{i + 1}. {genero}")
            print("0. Salir")  # Opción para salir
            
            try:
                seleccion_genero = int(input("Selecciona un género por su número (o '0' para salir): "))
                if seleccion_genero == 0:
                    print("¡Gracias por usar el sistema de recomendación! ¡Hasta luego!")
                    return  # Salir del programa
                
                genero_seleccionado = generos[seleccion_genero - 1]
                
                # Incrementamos el contador de selecciones para el género seleccionado
                selecciones[genero_seleccionado] += 1
                
                # Verificamos si el género ha sido seleccionado 3 veces
                if selecciones[genero_seleccionado] == 3:
                    print(f"\nHas seleccionado '{genero_seleccionado}'.")
                    break
            except (ValueError, IndexError):
                print("Selección inválida. Intenta de nuevo.")
        
        # Generaamos recomendaciones basadas en el género seleccionado 3 veces
        recomendaciones = recomendar_juegos(juegos, genero_seleccionado)
        
        if recomendaciones:
            print(f"\nTe recomendamos los siguientes juegos del género '{genero_seleccionado}':")
            for juego in recomendaciones[:20]:  # Mostramos solo las primeras 20 recomendaciones
                print(f"- {juego['Nombre']} - Género: {juego['Genero']}")
        else:
            print(f"\nNo hay juegos del género '{genero_seleccionado}' para recomendar.")
        
        # Preguntaamos al usuario si desea volver a elegir géneros o salir
        opcion = input("\n¿Qué deseas hacer?\n1. Volver a elegir géneros\n2. Salir\nSelecciona una opción (1 o 2): ")
        if opcion == '2':
            print("¡Gracias por usar el sistema de recomendación! ¡Hasta luego!")
            break 

if __name__ == "__main__":
    main()