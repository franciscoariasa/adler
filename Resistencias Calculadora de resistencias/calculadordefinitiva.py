def obtener_colores_de_valor(valor):
    colores = ["negro", "marrón", "rojo", "naranja", "amarillo", 
               "verde", "azul", "violeta", "gris", "blanco"]
    
    if valor < 1:
        return "Este script básico requiere valores >= 1 ohm."

    # Convertimos a entero y luego a string para procesar dígitos
    s_valor = str(int(valor))
    
    if len(s_valor) == 1:
        b1, b2 = "negro", colores[int(s_valor[0])]
        exponente = 0
    else:
        b1 = colores[int(s_valor[0])]
        b2 = colores[int(s_valor[1])]
        # El exponente es el número de dígitos restantes después de los dos primeros
        exponente = len(s_valor) - 2

    # Evitamos error si el exponente es mayor a la lista de colores
    if exponente >= len(colores):
        return "Valor demasiado alto para este cálculo."

    mult_color = colores[exponente]
    return f"Bandas: {b1.capitalize()}, {b2.capitalize()}, {mult_color.capitalize()}"

def calcular_resistencia():
    colores_valores = {
        "negro": 0, "marrón": 1, "rojo": 2, "naranja": 3,
        "amarillo": 4, "verde": 5, "azul": 6, "violeta": 7,
        "gris": 8, "blanco": 9
    }

    multiplicadores = {
        "negro": 1, "marrón": 10, "rojo": 100, "naranja": 1000,
        "amarillo": 10000, "verde": 100000, "azul": 1000000,
        "dorado": 0.1, "plateado": 0.01
    }

    tolerancias = {
        "marrón": "1%", "rojo": "2%", "verde": "0.5%",
        "azul": "0.25%", "violeta": "0.1%", "dorado": "5%", "plateado": "10%"
    }

    print("\n--- Calculadora de Resistencias (4 bandas) ---")
    try:
        b1 = input("Color de la 1ª banda: ").lower().strip()
        b2 = input("Color de la 2ª banda: ").lower().strip()
        b3 = input("Color del multiplicador (3ª banda): ").lower().strip()
        b4 = input("Color de la tolerancia: ").lower().strip()

        valor = (colores_valores[b1] * 10 + colores_valores[b2]) * multiplicadores[b3]
        tol = tolerancias.get(b4, "Desconocida")

        print(f"\nResultado: {valor} Ω con una tolerancia de ±{tol}")
        
        if valor >= 1000:
            print(f"En notación simplificada: {valor/1000} kΩ")

    except KeyError as e:
        print(f"Error: El color {e} no es válido.")

def menu():
    while True: # Bucle para que el programa no se cierre de inmediato
        print("\n--- SISTEMA DE RESISTENCIAS ---")
        print("1. Colores -> Ohmios")
        print("2. Ohmios -> Colores (Inverso)")
        print("3. Salir")
        opcion = input("Seleccione una opción: ")

        if opcion == "1":
            calcular_resistencia()
        elif opcion == "2":
            try:
                val = float(input("Ingrese el valor en Ohmios (Ω): "))
                resultado = obtener_colores_de_valor(val)
                print(f"\nResultado inverso: {resultado}")
            except ValueError:
                print("Error: Ingrese un número válido.")
        elif opcion == "3":
            print("¡Hasta luego!")
            break
        else:
            print("Opción no válida.")

if __name__ == "__main__":
    menu()
