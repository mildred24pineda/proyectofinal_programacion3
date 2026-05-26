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
        if str(nuevo_nodo.dato) < str(actual.dato):
            if actual.izquierda is None:
                actual.izquierda = nuevo_nodo
            else:
                self._insertar_recursivo(actual.izquierda, nuevo_nodo)
        else:
            if actual.derecha is None:
                actual.derecha = nuevo_nodo
            else:
                self._insertar_recursivo(actual.derecha, nuevo_nodo)

    def preorden(self): return self._recorrer_preorden(self.raiz, [])
    def _recorrer_preorden(self, nodo, lista):
        if nodo:
            lista.append(nodo.dato)
            self._recorrer_preorden(nodo.izquierda, lista)
            self._recorrer_preorden(nodo.derecha, lista)
        return lista

    def inorden(self): return self._recorrer_inorden(self.raiz, [])
    def _recorrer_inorden(self, nodo, lista):
        if nodo:
            self._recorrer_inorden(nodo.izquierda, lista)
            lista.append(nodo.dato)
            self._recorrer_inorden(nodo.derecha, lista)
        return lista

    def postorden(self): return self._recorrer_postorden(self.raiz, [])
    def _recorrer_postorden(self, nodo, lista):
        if nodo:
            self._recorrer_postorden(nodo.izquierda, lista)
            self._recorrer_postorden(nodo.derecha, lista)
            lista.append(nodo.dato)
        return lista

    def obtener_metricas(self):
        return {
            "altura": self._calcular_altura(self.raiz),
            "total_nodos": self._contar_nodos(self.raiz)
        }
    
    def _calcular_altura(self, nodo):
        if nodo is None: return 0
        return 1 + max(self._calcular_altura(nodo.izquierda), self._calcular_altura(nodo.derecha))
    
    def _contar_nodos(self, nodo):
        if nodo is None: return 0
        return 1 + self._contar_nodos(nodo.izquierda) + self._contar_nodos(nodo.derecha)

    def obtener_estructura_grafica(self):
        nodos = []
        aristas = []
        contador = [0]
        
        def recorrer(nodo, padre_id=None):
            if nodo is None:
                return
            
            id_actual = contador[0]
            contador[0] += 1
            
            nodos.append({
                "id": id_actual,
                "label": str(nodo.dato),
                "color": {"background": "#3b82f6", "border": "#2563eb"}
            })
            
            if padre_id is not None:
                aristas.append({"from": padre_id, "to": id_actual})
            
            # Recorrer izquierda y derecha
            recorrer(nodo.izquierda, id_actual)
            recorrer(nodo.derecha, id_actual)
        
        recorrer(self.raiz)
        return {"nodos": nodos, "aristas": aristas}