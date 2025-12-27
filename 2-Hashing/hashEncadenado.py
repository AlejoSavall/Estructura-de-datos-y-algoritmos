from claseNodo import nodo
import numpy as np
from primo import obtener_primo

class tablaHashing:
    __tamaño: int
    __tabla: np.ndarray

    def __init__(self,claves=500, colisiones):
        self.__tamaño = obtener_primo(round(claves/colisiones))
        self.__tabla = np.array([nodo(None) for _ in range(self.__tamaño)], dtype=object)
    
    def hashDivision(self, key):
        return key % self.__tamaño

    def hashExtraccion(self, key):
        strKey = str(key)
        numKey = int(strKey[-3:])
        return numKey % self.__tamaño

    def hashPlegedo(self, key):
        strKey = str(key)
        sum=0
        for i in range(0, len(strKey), 2):
            sum += int(strKey[i:i+2])
        return sum % self.__tamaño

    def hashCuadradoMedio(self, key):
        strKey = str(key**2)
        medio = len(strKey) // 2
        if medio % 2 == 0:
            return int(strKey[medio-1:medio+1]) % self.__tamaño
        else:
            return int(strKey[medio]) % self.__tamaño
        
    def hashClaveAlfaNumerica(self, key):
        strKey = str(key)
        suma = 0
        for i, char in enumerate(strKey):
            valor_ascii = ord(char)
            suma += valor_ascii * (i)
        return suma % self.__tamaño

    def insert(self, key):
        index = self.hashDiv(key)
        nuevoNodo = nodo(key)
        nuevoNodo.setSiguiente(self.__tabla[index].getSiguiente())
        self.__tabla[index].setSiguiente(nuevoNodo)
    
    def search(self, key):
        index = self.hashDiv(key)
        longi = 1
        aux = self.__tabla[index].getSiguiente()
        while aux is not None:
            if aux.getObjeto() == key:
                print("Se encontro el valor, en la posicion: ", index + 1)
                print("Longitud de la busqueda: ", longi)
                return
            aux = aux.getSiguiente()
            longi += 1
        print("No se encontro el valor")
        print("Longitud de la busqueda: ", longi)
    
    def display(self):
        for i in range(self.__tamaño):
            print(i+1, ":", self.__tabla[i])