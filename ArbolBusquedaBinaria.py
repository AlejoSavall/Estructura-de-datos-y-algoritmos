class Nodo:
    def __init__(self, dato):
        self.__dato = dato
        self.__izquierda = None 
        self.__derecha = None

    def getdato(self):
        return self.__dato
    
    def setdato (self,x):
        self.__dato=x

    def getizquierda(self):
        return self.__izquierda

    def setizquierda(self, i):
        self.__izquierda = i 

    def getderecha(self):
        return self.__derecha

    def setderecha(self, d):
        self.__derecha = d

class ArbolBST:
    __raiz: Nodo
    def __init__(self):
        self.__raiz = None

    def getraiz(self):
        return self.__raiz
    
    def vacia(self):
        return self.__raiz is None

    def insertar(self, dato, nodo=None):
        if self.__raiz is None:
            self.__raiz = Nodo(dato)
        if nodo is None:
            nodo = self.__raiz
        if dato < nodo.getdato():
            if nodo.getizquierda() is None:
                nodo.setizquierda(Nodo(dato))
            else:
                self.insertar(dato, nodo.getizquierda())
        elif dato > nodo.getdato():  # Solo permite valores mayores en el lado derecho
            if nodo.getderecha() is None:
                nodo.setderecha(Nodo(dato))
            else:
                self.insertar(dato, nodo.getderecha())
        elif dato == nodo.getdato():
            print(f"El valor {dato} ya existe en el árbol, no se insertará de nuevo.")

    def recorrer(self, nodo=None, orden="inorden"):
        if nodo is None:
            nodo = self.__raiz
            if self.vacia():
                print("El árbol está vacío")
        if orden == "preorden":
            print(nodo.getdato(), end=" ")
        if nodo.getizquierda() is not None:
            self.recorrer(nodo.getizquierda(), orden)
        if orden == "inorden":
            print(nodo.getdato(), end=" ")
        if nodo.getderecha() is not None:
            self.recorrer(nodo.getderecha(), orden)
        if orden == "postorden":
            print(nodo.getdato(), end=" ")

    def suprimir(self ,x , nodo=None):
        if nodo is None:
            nodo=self.__raiz
        if x < nodo.getdato():
            nodo.setizquierda(self.suprimir(x, nodo.getizquierda()))
        elif x > nodo.getdato():
            nodo.setderecha(self.suprimir(x,nodo.getderecha()))
        else:
            if nodo.getizquierda() is None:
                return nodo.getderecha()
            elif nodo.getderecha() is None:
                return nodo.getizquierda()
            sucesor = nodo.getderecha()
            while sucesor.getizquierda() is not None:
                sucesor = sucesor.getizquierda()
            nodo.setdato(sucesor.getdato())
            nodo.setderecha(self.suprimir(sucesor.getdato(),nodo.getderecha()))
        return nodo
    
    def hijo(self, z, x):
        if z is None:
            return False
        if (z.getizquierda() is not None and z.getizquierda().getdato() == x) or \
            (z.getderecha() is not None and z.getderecha().getdato() == x):
            return True

    def padre(self, z, x):
        if z is None or (z.getizquierda() is None and z.getderecha() is None):
            return False
        return (z.getizquierda() is not None and z.getizquierda().getdato() == x) or \
            (z.getderecha() is not None and z.getderecha().getdato() == x)

    def descendiente_directo(self, padre_valor, hijo_valor): ## ACA BOMBONSITO
        if self.vacia():
            print("Árbol vacío")
            return False
        nodo = self.__raiz
        while nodo is not None:
            if padre_valor == nodo.getdato():
                izq = nodo.getizquierda()
                der = nodo.getderecha()
                es_desc = (
                    (izq is not None and izq.getdato() == hijo_valor) or
                    (der is not None and der.getdato() == hijo_valor)
                )
                if es_desc:
                    print(f"{hijo_valor} es descendiente directo de {padre_valor}")
                    return True
                else:
                    print(f"{hijo_valor} no es descendiente directo de {padre_valor}")
                    return False
            elif padre_valor < nodo.getdato():
                nodo = nodo.getizquierda()
            else:
                nodo = nodo.getderecha()
        print(f"El nodo {padre_valor} no existe en el árbol")
        return False
    
    def nivel(self, x):
        if self.vacia():
            print("Árbol vacío")
        else:
            cont = 0
            aux = self.__raiz
            while aux is not None:
                if aux.getdato() == x:
                    print(f"El elemento está en el nivel {cont}")
                    return cont
                elif aux.getdato() > x:
                    aux = aux.getizquierda()
                elif aux.getdato() < x:
                    aux = aux.getderecha()
                cont += 1
            print("El elemento no está en el árbol")

    def buscar (self,x):
        aux=self.__raiz
        if self.vacia():
            print("Árbol vacío")
        else:
            cont = 0  # Para almacenar el nivel
            padre = None  # Para almacenar el nodo padre
            while aux is not None:
                if aux.getdato() == x:
                    print(f"SE ENCONTRÓ EL DATO: {x}")
                    # Mostrar el padre (si existe)
                    if padre:
                        print(f"PADRE: {padre.getdato()}")
                    else:
                        print("El nodo no tiene padre (es la raíz)")
                    # Mostrar hijos (si tiene)
                    if aux.getizquierda():
                        print(f"HIJO IZQUIERDO: {aux.getizquierda().getdato()}")
                    else:
                        print("No tiene hijo izquierdo")
                    if aux.getderecha():
                        print(f"HIJO DERECHO: {aux.getderecha().getdato()}")
                    else:
                        print("No tiene hijo derecho")
                    # Mostrar el nivel del nodo
                    print(f"NIVEL: {cont}")
                    return True
                elif aux.getdato() > x:
                    padre = aux
                    aux = aux.getizquierda()
                elif aux.getdato() < x:
                    padre = aux
                    aux = aux.getderecha()
                cont += 1
        print("No se encontró el elemento en el árbol")
        return False
    
    def hoja (self,x):
        aux=self.__raiz
        if self.vacia():
            print("Árbol vacío")
        else:
            while aux is not None:
                if aux.getdato() == x:
                    if aux.getizquierda() is None and aux.getderecha() is None:
                        print(f"EL ELEMENTO {x} ES UNA HOJA")
                    else:
                        print(f"EL ELEMENTO {x} NO ES UNA HOJA")
                    return
                elif x < aux.getdato():
                    aux = aux.getizquierda()
                elif x > aux.getdato():
                    aux = aux.getderecha()
            print(f"EL ELEMENTO {x} NO SE ENCONTRÓ EN EL ÁRBOL")

    def _camino(self, nodo, valor, camino_actual):
        if nodo is None:
            return None

        camino_actual.append(nodo.getdato())  # agregamos el nodo actual

        if valor == nodo.getdato():
            return camino_actual

        elif valor < nodo.getdato():
            return self._camino(nodo.getizquierda(), valor, camino_actual)

        else:
            return self._camino(nodo.getderecha(), valor, camino_actual)

    def camino1(self, valor):
        return self._camino(self.__raiz, valor, [])


    def camino2(self, x):
        aux = self.__raiz
        camino = []  # lista vacía para guardar el recorrido
        if self.vacia():
            print("Árbol vacío")
            return []
        while aux is not None:
            camino.append(aux.getdato())  # agrego el nodo actual al camino
            if aux.getdato() == x:
                print(f"Camino hasta {x}: {camino}")
                return camino
            elif x < aux.getdato():
                aux = aux.getizquierda()
            else:
                aux = aux.getderecha()
        print(f"El elemento {x} no se encontró en el árbol.")
        return []

    def contar_descendientes(self, nodo, clave):
        if nodo is None:
            return -1 
        if nodo.getdato() == clave:
            return self.__contar(nodo) -1 # esto es poque se autocuenta
        # Continuar la búsqueda en el subárbol correspondiente
        elif clave < nodo.getdato():
            return self.contar_descendientes(nodo.getizquierda(), clave)
        elif clave > nodo.getdato():
            return self.contar_descendientes(nodo.getderecha(), clave)

    def __contar(self, nodo):
        # Cuenta todos los descendientes de un nodo (incluyendo el propio nodo)
        if nodo is None:
            return 0
        return 1 + self.__contar(nodo.getizquierda()) + self.__contar(nodo.getderecha())
    


    def contar_un_hijo(self, nodo=None):
        if nodo is None:
            nodo = self.__raiz
        izquierda = nodo.getizquierda()
        derecha = nodo.getderecha()
        contador = 0
        if (izquierda is None and derecha is not None) or (izquierda is not None and derecha is None):
            contador += 1
        if izquierda is not None:
            contador += self.contar_un_hijo(izquierda)
        if derecha is not None:
            contador += self.contar_un_hijo(derecha)
        return contador

    def imprimir_nivel(self, nivel_objetivo, nodo=None, nivel_actual=1):
        if nodo is None:
            nodo = self.__raiz
            if nodo is None:
                print("El árbol está vacío")
                return
        if nivel_actual == nivel_objetivo:
            print(nodo.getdato(), end=" ")
        elif nivel_actual < nivel_objetivo:
            if nodo.getizquierda() is not None:
                self.imprimir_nivel(nivel_objetivo, nodo.getizquierda(), nivel_actual + 1)
            if nodo.getderecha() is not None:
                self.imprimir_nivel(nivel_objetivo, nodo.getderecha(), nivel_actual + 1)

    
    def grado(self, clave, nodo = None):
        if nodo is None:
            nodo = self.__raiz
            if nodo is None:
                return -1
        
        if nodo.get_dato() == clave:
            cont = 0
            if nodo.getderecha() is not None:
                cont+=1
            if nodo.get_izquierda() is not None:
                cont+=1
            return cont

        if clave > nodo.get_dato():
            return self.grado(clave, nodo.get_derecha())
        else:
            return self.grado(clave, nodo.getizquierda())


# Ejemplo de uso:
if __name__ == '__main__':
    arbol = ArbolBST()
    arbol.insertar(5)
    arbol.insertar(2)
    arbol.insertar(20)
    arbol.insertar(30)
    arbol.insertar(1)


    arbol.recorrer()
    print(arbol.contar_un_hijo())
    arbol.imprimir_nivel(2)


    '''
    clave = 30
    descendientes = arbol.contar_descendientes(arbol.getraiz(), clave)
    if descendientes == -1:
        print(f"La clave {clave} no se encuentra en el árbol.")
    else:
        print(f"La cantidad de descendientes del nodo con clave {clave} es: {descendientes}")
    arbol.suprimir(70)
    arbol.recorrer()
    print(arbol.hijo(arbol.getraiz(), 70))
    print(arbol.padre(arbol.getraiz(), 70))'''