def distancia_edicion(str1, str2):
    m = len(str1)
    n = len(str2)
    
    # Crear la tabla (matriz) para guardar resultados
    # Usa (m+1) x (n+1)
    dp = [[0] * (n + 1) for _ in range(m + 1)]

    # Inicializar la tabla
    for i in range(m + 1):
        for j in range(n + 1):
            # Caso base: si la primera cadena está vacía
            if i == 0:
                dp[i][j] = j  # Se necesitan j inserciones
            
            # Caso base: si la segunda cadena está vacía
            elif j == 0:
                dp[i][j] = i  # Se necesitan i borrados
            
            # Si los caracteres son iguales
            elif str1[i - 1] == str2[j - 1]:
                dp[i][j] = dp[i - 1][j - 1]
            
            # Si los caracteres son diferentes
            else:
                dp[i][j] = 1 + min(dp[i][j - 1],      # Insertar
                                   dp[i - 1][j],      # Borrar
                                   dp[i - 1][j - 1])  # Sustituir
    
    # El resultado final está en la última celda de la tabla
    return dp[m][n]

# --- BLOQUE PRINCIPAL (MAIN) ---
# Este código solo se ejecuta si corres este archivo directamente
if __name__ == "__main__":
    
    # --- Prueba Interactiva ---
    # Para que puedas probarlo en vivo durante la presentación
    
    print("Calculadora de Distancia de Edición (Levenshtein)")
    
    # Pedir las palabras por teclado
    str_a = input("Ingresa la primera palabra: ")
    str_b = input("Ingresa la segunda palabra: ")
    
    # Calcular y mostrar el resultado
    dist_usuario = distancia_edicion(str_a, str_b)
    print(f"\nLa distancia de edición entre '{str_a}' y '{str_b}' es: {dist_usuario}")