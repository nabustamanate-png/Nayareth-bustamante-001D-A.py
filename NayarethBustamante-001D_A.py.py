
juegos = {
    'G001': ['Eclipse Runner', 'PC', 'accion', 'T', True, 'NovaStudio'],
    'G002': ['Puzzle Atlas', 'Switch', 'puzzle', 'E', False, 'BrightWorks'],
    'G003': ['Sky Legends', 'PS5', 'aventura', 'T', True, 'OrionGames'],
    'G004': ['Racing Pulse', 'PC', 'carreras', 'E', True, 'VelocityLab'],
    'G005': ['Mystic Farm', 'Switch', 'simulacion', 'E', False, 'GreenSeed'],
    'G006': ['Shadow Tactics', 'Xbox', 'estrategia', 'M', False, 'IronGate'],
}

inventario = {
    'G001': [9990, 7],
    'G002': [19990, 0],
    'G003': [42990, 3],
    'G004': [14990, 5],
    'G005': [17990, 9],
    'G006': [39990, 2],
}


def mostrar_menu():
    print("\n MENÚ PRINCIPAL ")
    print("1. Stock por plataforma")
    print("2. Búsqueda de juegos por rango de precio")
    print("3. Actualizar precio de juego")
    print("4. Agregar juego")
    print("5. Eliminar juego")
    print("6. Salir")

def leer_opcion():
    while True:
        try:
            opcion = int(input("Seleccione una opción: "))
            if 1 <= opcion <= 6:
                return opcion
            else:
                print("Opción no válida. Intente de nuevo.")
        except ValueError:
            print("Por favor, ingrese un número entero.")


def stock_plataforma(plataforma):
    total_stock = 0
    plataforma = plataforma.lower()
    
    for codigo, datos in juegos.items():
        if datos[1].lower() == plataforma:
            if codigo in inventario:
                total_stock += inventario[codigo][1]
                
    print(f"El stock total para la plataforma {plataforma.upper()} es: {total_stock}")



def busqueda_precio(p_min, p_max):
    resultados = []
    
    for codigo, datos_inventario in inventario.items():
        precio = datos_inventario[0]
        stock = datos_inventario[1]
        
        if p_min <= precio <= p_max and stock > 0:
            if codigo in juegos:
                titulo = juegos[codigo][0]
                resultados.append(f"{titulo}--{codigo}")
                
    if len(resultados) > 0:
        resultados.sort()
        print("\nJuegos encontrados:")
        for juego_formateado in resultados:
            print(juego_formateado)
    else:
        print("No hay juegos en ese rango de precios.")

def buscar_juegos_precio():
    while True:
        try:
            p_min = int(input("Ingrese el precio mínimo: "))
            p_max = int(input("Ingrese el precio máximo: "))
            
            if p_min >= 0 and p_max >= 0 and p_min <= p_max:
                busqueda_precio(p_min, p_max)
                break
            else:
                print("Error: Los precios deben ser mayores o iguales a cero, y el mínimo menor o igual al máximo.")
        except ValueError:
            print("Debe ingresar valores enteros.")


# --- OPCIÓN 3: ACTUALIZAR PRECIO DE JUEGO ---
def buscar_codigo(codigo):
    for clave in inventario.keys():
        if clave.lower() == codigo.lower():
            return True
    return False

def actualizar_precio(codigo, nuevo_precio):
    if buscar_codigo(codigo):
        for clave in inventario.keys():
            if clave.lower() == codigo.lower():
                inventario[clave][0] = nuevo_precio
                return True
    return False

def Actualizar_precio_juego():
    while True:
        codigo_ingresado = input("Ingrese el código del juego: ")
        
        while True:
            try:
                nuevo_precio = int(input("Ingrese el nuevo precio: "))
                if nuevo_precio > 0:
                    break
                else:
                    print("El precio debe ser mayor a 0.")
            except ValueError:
                print("Error: Debe ingresar un número entero.")
        
        if actualizar_precio(codigo_ingresado, nuevo_precio):
            print("Precio actualizado")
        else:
            print("El código no existe")
        
        respuesta = input("\n¿Desea actualizar otro precio (s/n)?: ").lower()
        if respuesta != 's':
            print("Volviendo al menú principal...")
            break


# --- OPCIÓN 4: AGREGAR JUEGO ---
def validar_codigo(codigo):
    if not codigo.strip():
        return False
    for clave in juegos.keys():
        if clave.lower() == codigo.strip().lower():
            return False
    return True

def validar_texto(texto):
    return bool(texto.strip())

def validar_clasificacion(clasificacion):
    return clasificacion.strip() in ['E', 'T', 'M']

def validar_multiplayer(multiplayer):
    return multiplayer.strip().lower() in ['s', 'n']

def validar_precio(precio_str):
    try:
        precio = int(precio_str)
        return precio > 0
    except ValueError:
        return False

def validar_stock(stock_str):
    try:
        stock = int(stock_str)
        return stock >= 0
    except ValueError:
        return False

def agregar_juego(codigo, titulo, plataforma, genero, clasificacion, multiplayer, editor, precio, stock):
    for clave in juegos.keys():
        if clave.lower() == codigo.strip().lower():
            return False
            
    cod_final = codigo.strip().upper()
    mp_bool = True if multiplayer.strip().lower() == 's' else False
    
    juegos[cod_final] = [titulo.strip(), plataforma.strip(), genero.strip(), clasificacion.strip(), mp_bool, editor.strip()]
    inventario[cod_final] = [int(precio), int(stock)]
    return True

def Agregar_juego():
    print("\n--- REGISTRAR NUEVO JUEGO ---")
    codigo = input("Código: ")
    titulo = input("Título: ")
    plataforma = input("Plataforma: ")
    genero = input("Género: ")
    clasificacion = input("Clasificación (E, T, M): ")
    multiplayer = input("¿Es multiplayer? (s/n): ")
    editor = input("Editor: ")
    precio = input("Precio: ")
    stock = input("Stock: ")
    
    if not validar_codigo(codigo):
        print("Error: El código no puede estar vacío ni repetirse.")
        return
    if not validar_texto(titulo):
        print("Error: El título no puede estar vacío.")
        return
    if not validar_texto(plataforma):
        print("Error: La plataforma no puede estar vacía.")
        return
    if not validar_texto(genero):
        print("Error: El género no puede estar vacío.")
        return
    if not validar_clasificacion(clasificacion):
        print("Error: La clasificación debe ser exactamente 'E', 'T' o 'M'.")
        return
    if not validar_multiplayer(multiplayer):
        print("Error: En multiplayer debe ingresar 's' o 'n'.")
        return
    if not validar_texto(editor):
        print("Error: El editor no puede estar vacío.")
        return
    if not validar_precio(precio):
        print("Error: El precio debe ser un número entero mayor que cero.")
        return
    if not validar_stock(stock):
        print("Error: El stock debe ser un número entero mayor o igual a cero.")
        return
        
    if agregar_juego(codigo, titulo, plataforma, genero, clasificacion, multiplayer, editor, precio, stock):
        print("Juego agregado")
    else:
        print("El código ya existe")


# --- OPCIÓN 5: ELIMINAR JUEGO ---
def eliminar_registro_juegos(codigo):
    codigo_busqueda = codigo.lower()
    for clave in juegos.keys():
        if clave.lower() == codigo_busqueda:
            del juegos[clave]
            if clave in inventario:
                del inventario[clave]
            return True
    return False

def eliminar_juego():
    print("\n--- ELIMINAR JUEGO ---")
    codigo_ingresado = input("Ingrese el código del juego que desea eliminar: ")
    
    if eliminar_registro_juegos(codigo_ingresado):
        print("Operación exitosa: El juego ha sido eliminado.")
    else:
        print("El código no existe.")


# --- EJECUCIÓN PRINCIPAL ---
while True:
    mostrar_menu()
    opcion = leer_opcion()

    if opcion == 1:
        plat = input("Ingrese la plataforma (PC, Switch, PS5, Xbox): ")
        stock_plataforma(plat)

    elif opcion == 2:
        buscar_juegos_precio()

    elif opcion == 3:
        Actualizar_precio_juego()

    elif opcion == 4:
        Agregar_juego()

    elif opcion == 5:
        eliminar_juego()
        
    elif opcion == 6:
        print("Programa finalizado. ¡Adiós!")
        break
