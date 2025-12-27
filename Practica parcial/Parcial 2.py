import numpy as np

def buscarNodo(self,nodo):
    aux=self.__raiz
    while aux is not None:
        if aux.getObjeto()==nodo:
            return aux
        elif nodo>aux.getObjeto():
            aux=aux.getDerecha()
        else: 
            aux=aux.getIzquierda()
    return None

def descendietes(self,nodo):    
    nodox=self.buscarNodo(nodo) 
    if nodox is None:
        return 0
    if nodox.getObjeto()==nodo:
        cant=1
    else:
        return 1 + self.descentientes(nodo.getIzquierda(), self.descendientes(nodo.getDerecha()))
    

def gradoSalida(self,nodo):
    grado=np.sum(self.__matriz[nodo]!=0)
    return grado

def gradoEntrada(self,nodo):
    grado=np.sum(self.__matriz[:,nodo]!=0)
    return grado

def fuente(self,nodo):
    return self.gradoSalida(nodo)>0 and self.gradoEntrada(nodo)==0

def imprimirNodos(self):
    for i in range(self.__numVertices):
        if self.fuente(i):
            print(f"vertices {i}")


#---------------------------------------------------------------------------------------------------------------------------------------------------------


def gradoRecursivo(self,nodoActual, nodoBuscado):
        if nodoBuscado == nodoActual.getObjeto(): #3ut
            grado = 0 #1ut
            if nodoActual.getIzquierda() is not None: #2ut
                grado += 1 #2ut
            if nodoActual.getDerecha() is not None: #2ut
                grado += 1 #2ut
            return grado
        elif nodoBuscado < nodoActual.getObjeto(): #2ut
            return self._gradoRecursivo(nodoActual.getIzquierda(), nodoBuscado) #3n
        else:
            return self._gradoRecursivo(nodoActual.getDerecha(), nodoBuscado) #3n
        
        #6n +14


def nodosHojas(self,aux):
    if aux is None:
        return None
    if aux.getIzquierda() is None and aux.getDerecha() is None: #5ut
            print(f"{aux.getObjeto()}")
    else:
        self.nodosHojas(aux.getIzquierda())  
        self.nodosHojas(aux.getDerecha()) 






def camino(self, inicio, fin):
    visitados = [False] * self.__numVertices
    pila = [(inicio, [inicio])]

    while pila:
        nodoActual, camino = pila.pop()
        if nodoActual == fin:
            return camino
        if not visitados[nodoActual]:
            for vecino in range(self.__numVertices):
                if self.__matrizAdjacencia[nodoActual][vecino] != 0 and not visitados[vecino]:
                    pila.append((vecino, camino + [vecino]))
                    return True
    return False

def imprimirCamino(self):
    nodo1=print("Ingrese un nodo")
    nodo2=print("Ingrese otro nodo")
    if self.camino(nodo1,nodo2) == True:
        print("Existe camino")
    else:
        print("No existe")