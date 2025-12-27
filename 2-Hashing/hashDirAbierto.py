import numpy as np
from primo import obtener_primo
class tablaHashing:
    __tamaño: int
    __tabla: np.ndarray

    def __init__(self,tamaño=500):
        self.__tamaño = obtener_primo(round(tamaño/0.7))
        self.__tabla = np.full(self.__tamaño, None, dtype=object)
        
    def hashDiv(self, key):
        return key % self.__tamaño

    def hashExt(self, key):
        strKey = str(key)
        numKey = int(strKey[-3:])
        return numKey % self.__tamaño

    def hashPleg(self, key):
        strKey = str(key)
        sum=0
        for i in range(0, len(strKey), 2):
            sum += int(strKey[i:i+2])
        return sum % self.__tamaño

    def hashCuadMedio(self, key):
        strKey = str(key**2)
        medio = len(strKey) // 2
        if medio % 2 == 0:
            return int(strKey[medio-1:medio+1]) % self.__tamaño
        else:
            return int(strKey[medio]) % self.__tamaño
        
    def hashClaveAlfa(self, key):
        strKey = str(key)
        suma = 0
        for i, char in enumerate(strKey):
            valor_ascii = ord(char)
            suma += valor_ascii * (i)
        return suma % self.__tamaño

    def insert(self, key):
        index = self.hashDiv(key) #1ut
        if self.__tabla[index] == None: #2ut
            self.__tabla[index] = key #2ut
        else:
            i = 1 #1ut
            while i < self.__tamaño: #n
                nuevoIndex = (index + i) % self.__tamaño #3ut
                if self.__tabla[nuevoIndex] == None: #2ut
                    self.__tabla[nuevoIndex] = key #2ut
                    break
                i += 1 #2ut

                #6 + 9n e O(n)
    
    def search(self, key):
        index = self.hashDiv(key)
        longi=1
        if self.__tabla[index] == key:
            print("Se encontro el valor, en la posicion: ", index+1)
            print("Longitud de la busqueda: ", longi)
        else:
            i = 1
            while i < self.__tamaño:
                nuevoIndex = (index + i) % self.__tamaño
                longi+=1
                if self.__tabla[nuevoIndex] == key:
                    print("Se encontro el valor, en la posicion: ", nuevoIndex+1)
                    print("Longitud de la busqueda: ", longi)
                i += 1
            if i > self.__tamaño:
                print("No se encontro el valor")
                print("Longitud de la busqueda: ", longi)
    
    def display(self):
        for i in range(self.__tamaño):
            print(i+1, ":", self.__tabla[i])