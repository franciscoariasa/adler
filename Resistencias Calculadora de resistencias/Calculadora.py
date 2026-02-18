def calcular_resistencia():
    # Diccionario de valores de colores
    colores = {
        "negro": 0, "marrón": 1, "rojo": 2, "naranja": 3,
        "amarillo": 4, "verde": 5, "azul": 6, "violeta": 7,
        "gris": 8, "blanco": 9
    }

    # Diccionario de multiplicadores (10^n)
    multiplicadores = {
        "negro": 1, "marrón": 10, "rojo": 100, "naranja": 1000,
        "amarillo": 10000, "verde": 100000, "azul": 1000000,
        "dorado": 0.1, "plateado": 0.01
    }

    # Diccionario de tolerancias
    tolerancias = {
        "marrón": "1%", "rojo": "2%", "verde": "0.5%",
        "azul": "0.25%", "violeta": "0.1%", "dorado": "5%", "plateado": "10%"
    }

    print("--- Calculadora de Resistencias (4 bandas) ---")
    try:
        b1 = input("Color de la 1ª banda: ").lower()
        b2 = input("Color de la 2ª banda: ").lower()
        b3 = input("Color del multiplicador (3ª banda): ").lower()
        b4 = input("Color de la tolerancia: ").lower()

        # Cálculo: (Banda1 * 10 + Banda2) * Multiplicador
        valor = (colores[b1] * 10 + colores[b2]) * multiplicadores[b3]
        tol = tolerancias.get(b4, "Desconocida")

        print(f"\nResultado: {valor} Ω con una tolerancia de ±{tol}")
        
        if valor >= 1000:
            print(f"En notación simplificada: {valor/1000} kΩ")

    except KeyError as e:
        print(f"Error: El color {e} no es válido para esa banda.")

if __name__ == "__main__":
    calcular_resistencia()