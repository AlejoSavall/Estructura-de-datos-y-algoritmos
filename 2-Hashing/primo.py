def es_primo(n):
    if n < 2:
        return False
    for i in range(2, int(n**0.5) + 1):
        if n % i == 0:
            return False
    return True

def obtener_primo(n):
    if es_primo(n):
        return n
    siguiente = n + 1
    while not es_primo(siguiente):
        siguiente += 1
    return siguiente