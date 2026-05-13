class NodoAVL:
    def __init__(self, dato):
        self.dato = dato
        self.izquierda = None
        self.derecha = None
        self.altura = 1

class ArbolAVL:
    def __init__(self):
        self.raiz = None
    
    def obtener_altura(self, nodo):
        if not nodo:
            return 0
        return nodo.altura
    
    def obtener_balance(self, nodo):
        if not nodo:
            return 0
        return self.obtener_altura(nodo.izquierda) - self.obtener_altura(nodo.derecha)
    
    def rotar_derecha(self, z):
        y = z.izquierda
        t3 = y.derecha
        y.derecha = z
        z.izquierda = t3
        z.altura = 1 + max(self.obtener_altura(z.izquierda), self.obtener_altura(z.derecha))
        y.altura = 1 + max(self.obtener_altura(y.izquierda), self.obtener_altura(y.derecha))
        return y
    
    def rotar_izquierda(self, z):
        y = z.derecha
        t2 = y.izquierda
        y.izquierda = z
        z.derecha = t2
        z.altura = 1 + max(self.obtener_altura(z.izquierda), self.obtener_altura(z.derecha))
        y.altura = 1 + max(self.obtener_altura(y.izquierda), self.obtener_altura(y.derecha))
        return y
    
    def insertar(self, dato):
        self.raiz = self._insertar_recursivo(self.raiz, dato)
    
    def _insertar_recursivo(self, nodo, dato):
        if not nodo:
            return NodoAVL(dato)
        if dato < nodo.dato:
            nodo.izquierda = self._insertar_recursivo(nodo.izquierda, dato)
        else:
            nodo.derecha = self._insertar_recursivo(nodo.derecha, dato)
        
        nodo.altura = 1 + max(self.obtener_altura(nodo.izquierda), self.obtener_altura(nodo.derecha))
        balance = self.obtener_balance(nodo)
        
        # Caso LL
        if balance > 1 and dato < nodo.izquierda.dato:
            return self.rotar_derecha(nodo)
        # Caso RR
        if balance < -1 and dato > nodo.derecha.dato:
            return self.rotar_izquierda(nodo)
        # Caso LR
        if balance > 1 and dato > nodo.izquierda.dato:
            nodo.izquierda = self.rotar_izquierda(nodo.izquierda)
            return self.rotar_derecha(nodo)
        # Caso RL
        if balance < -1 and dato < nodo.derecha.dato:
            nodo.derecha = self.rotar_derecha(nodo.derecha)
            return self.rotar_izquierda(nodo)
        
        return nodo
    
    def eliminar(self, dato):
        self.raiz = self._eliminar_recursivo(self.raiz, dato)
    
    def _eliminar_recursivo(self, nodo, dato):
        if not nodo:
            return nodo
        if dato < nodo.dato:
            nodo.izquierda = self._eliminar_recursivo(nodo.izquierda, dato)
        elif dato > nodo.dato:
            nodo.derecha = self._eliminar_recursivo(nodo.derecha, dato)
        else:
            if not nodo.izquierda:
                return nodo.derecha
            elif not nodo.derecha:
                return nodo.izquierda
            temp = self._obtener_minimo(nodo.derecha)
            nodo.dato = temp.dato
            nodo.derecha = self._eliminar_recursivo(nodo.derecha, temp.dato)
        
        if not nodo:
            return nodo
        
        nodo.altura = 1 + max(self.obtener_altura(nodo.izquierda), self.obtener_altura(nodo.derecha))
        balance = self.obtener_balance(nodo)
        
        if balance > 1 and self.obtener_balance(nodo.izquierda) >= 0:
            return self.rotar_derecha(nodo)
        if balance > 1 and self.obtener_balance(nodo.izquierda) < 0:
            nodo.izquierda = self.rotar_izquierda(nodo.izquierda)
            return self.rotar_derecha(nodo)
        if balance < -1 and self.obtener_balance(nodo.derecha) <= 0:
            return self.rotar_izquierda(nodo)
        if balance < -1 and self.obtener_balance(nodo.derecha) > 0:
            nodo.derecha = self.rotar_derecha(nodo.derecha)
            return self.rotar_izquierda(nodo)
        
        return nodo
    
    def _obtener_minimo(self, nodo):
        actual = nodo
        while actual.izquierda:
            actual = actual.izquierda
        return actual
    
    def buscar(self, dato):
        return self._buscar_recursivo(self.raiz, dato)
    
    def _buscar_recursivo(self, nodo, dato):
        if not nodo or nodo.dato == dato:
            return nodo
        if dato < nodo.dato:
            return self._buscar_recursivo(nodo.izquierda, dato)
        return self._buscar_recursivo(nodo.derecha, dato)
    
    def obtener_todos(self):
        return self._recorrer_inorden(self.raiz, [])
    
    def _recorrer_inorden(self, nodo, lista):
        if nodo:
            self._recorrer_inorden(nodo.izquierda, lista)
            lista.append(nodo.dato)
            self._recorrer_inorden(nodo.derecha, lista)
        return lista
    
    def obtener_metricas(self):
        return {
            "altura": self.obtener_altura(self.raiz),
            "balance_raiz": self.obtener_balance(self.raiz),
            "total_nodos": self._contar_nodos(self.raiz)
        }
    
    def _contar_nodos(self, nodo):
        if not nodo:
            return 0
        return 1 + self._contar_nodos(nodo.izquierda) + self._contar_nodos(nodo.derecha)