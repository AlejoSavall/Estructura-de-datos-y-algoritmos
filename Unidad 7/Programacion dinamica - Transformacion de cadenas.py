def distancia_edicion(str1, str2):
    m = len(str1)
    n = len(str2)

    dp = [[0] * (n + 1) for _ in range(m + 1)]

    for i in range(m + 1):
        for j in range(n + 1):
            if i == 0:
                dp[i][j] = j 
            elif j == 0:
                dp[i][j] = i 
            elif str1[i - 1] == str2[j - 1]:
                dp[i][j] = dp[i - 1][j - 1]
            else:
                dp[i][j] = 1 + min(dp[i][j - 1],      # Insertar
                                   dp[i - 1][j],      # Borrar
                                   dp[i - 1][j - 1])  # Sustituir
    return dp[m][n]

if __name__ == "__main__":
    print("Calculadora de Distancia de Edición (Levenshtein)")
    str_a = input("Ingresa la primera palabra: ")
    str_b = input("Ingresa la segunda palabra: ")
    dist_usuario = distancia_edicion(str_a, str_b)
    print(f"\nLa distancia de edición entre '{str_a}' y '{str_b}' es: {dist_usuario}")