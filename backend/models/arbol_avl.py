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
        if not nodo: return 0
        return nodo.altura
    
    def obtener_balance(self, nodo):
        if not nodo: return 0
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
        if not nodo: return NodoAVL(dato)
        if dato < nodo.dato: nodo.izquierda = self._insertar_recursivo(nodo.izquierda, dato)
        else: nodo.derecha = self._insertar_recursivo(nodo.derecha, dato)
        
        nodo.altura = 1 + max(self.obtener_altura(nodo.izquierda), self.obtener_altura(nodo.derecha))
        balance = self.obtener_balance(nodo)
        
        if balance > 1 and dato < nodo.izquierda.dato: return self.rotar_derecha(nodo)
        if balance < -1 and dato > nodo.derecha.dato: return self.rotar_izquierda(nodo)
        if balance > 1 and dato > nodo.izquierda.dato:
            nodo.izquierda = self.rotar_izquierda(nodo.izquierda)
            return self.rotar_derecha(nodo)
        if balance < -1 and dato < nodo.derecha.dato:
            nodo.derecha = self.rotar_derecha(nodo.derecha)
            return self.rotar_izquierda(nodo)
        return nodo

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

    def obtener_metricas(self):
        return {
            "altura": self.obtener_altura(self.raiz),
            "balance_raiz": self.obtener_balance(self.raiz),
            "total_nodos": self._contar_nodos(self.raiz)
        }
    def _contar_nodos(self, nodo):
        if not nodo: return 0
        return 1 + self._contar_nodos(nodo.izquierda) + self._contar_nodos(nodo.derecha)

    def obtener_estructura_grafica(self):
        nodos = []
        aristas = []
        contador = [0]
        
        def recorrer(nodo, padre_id=None):
            if nodo is None: return
            
            id_actual = contador[0]
            contador[0] += 1
            nodos.append({"id": id_actual, "label": str(nodo.dato)})
            
            if padre_id is not None:
                aristas.append({"from": padre_id, "to": id_actual})
            
            recorrer(nodo.izquierda, id_actual)
            recorrer(nodo.derecha, id_actual)
        
        recorrer(self.raiz)
        return {"nodos": nodos, "aristas": aristas}