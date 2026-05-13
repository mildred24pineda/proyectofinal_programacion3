class NodoBinario:
    def __init__(self, dato):
        self.dato = dato
        self.izquierda = None
        self.derecha = None

class ArbolBinario:
    def __init__(self):
        self.raiz = None
    
    def insertar(self, dato):
        nuevo_nodo = NodoBinario(dato)
        if self.raiz is None:
            self.raiz = nuevo_nodo
        else:
            self._insertar_recursivo(self.raiz, nuevo_nodo)
    
    def _insertar_recursivo(self, actual, nuevo_nodo):
        if nuevo_nodo.dato < actual.dato:
            if actual.izquierda is None:
                actual.izquierda = nuevo_nodo
            else:
                self._insertar_recursivo(actual.izquierda, nuevo_nodo)
        else:
            if actual.derecha is None:
                actual.derecha = nuevo_nodo
            else:
                self._insertar_recursivo(actual.derecha, nuevo_nodo)
    
    def preorden(self):
        return self._recorrer_preorden(self.raiz, [])
    
    def _recorrer_preorden(self, nodo, lista):
        if nodo:
            lista.append(nodo.dato)
            self._recorrer_preorden(nodo.izquierda, lista)
            self._recorrer_preorden(nodo.derecha, lista)
        return lista
    
    def inorden(self):
        return self._recorrer_inorden(self.raiz, [])
    
    def _recorrer_inorden(self, nodo, lista):
        if nodo:
            self._recorrer_inorden(nodo.izquierda, lista)
            lista.append(nodo.dato)
            self._recorrer_inorden(nodo.derecha, lista)
        return lista
    
    def postorden(self):
        return self._recorrer_postorden(self.raiz, [])
    
    def _recorrer_postorden(self, nodo, lista):
        if nodo:
            self._recorrer_postorden(nodo.izquierda, lista)
            self._recorrer_postorden(nodo.derecha, lista)
            lista.append(nodo.dato)
        return lista
    
    def obtener_todos(self):
        # Retorna todos los nodos en una lista plana para facilitar visualización
        return self.preorden()
    
    def obtener_metricas(self):
        return {
            "altura": self._calcular_altura(self.raiz),
            "total_nodos": self._contar_nodos(self.raiz)
        }
    
    def _calcular_altura(self, nodo):
        if nodo is None:
            return 0
        return 1 + max(self._calcular_altura(nodo.izquierda), self._calcular_altura(nodo.derecha))
    
    def _contar_nodos(self, nodo):
        if nodo is None:
            return 0
        return 1 + self._contar_nodos(nodo.izquierda) + self._contar_nodos(nodo.derecha)