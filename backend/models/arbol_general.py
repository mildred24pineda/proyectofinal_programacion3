class NodoGeneral:
    def __init__(self, valor):
        self.valor = valor
        self.hijos = []

class ArbolGeneral:
    def __init__(self):
        self.raiz = None
    
    def insertar_raiz(self, valor):
        if self.raiz is None:
            self.raiz = NodoGeneral(valor)
            return True
        return False
    
    def agregar_hijo(self, valor_padre, valor_hijo):
        if self.raiz is None:
            return False
        
        # Buscar el nodo padre
        padre = self._buscar(self.raiz, valor_padre)
        if padre:
            padre.hijos.append(NodoGeneral(valor_hijo))
            return True
        return False
    
    def _buscar(self, nodo, valor):
        if nodo is None:
            return None
        if nodo.valor == valor:
            return nodo
        
        for hijo in nodo.hijos:
            resultado = self._buscar(hijo, valor)
            if resultado:
                return resultado
        return None
    
    def obtener_todos(self):
        # Recorrido por niveles (BFS) para visualizar la jerarquía
        if not self.raiz:
            return []
        
        resultado = []
        cola = [self.raiz]
        
        while cola:
            actual = cola.pop(0)
            resultado.append({
                "valor": actual.valor,
                "hijos": [h.valor for h in actual.hijos]
            })
            for hijo in actual.hijos:
                cola.append(hijo)
        
        return resultado
    
    def obtener_metricas(self):
        return {
            "altura": self._calcular_altura(self.raiz),
            "total_nodos": self._contar_nodos(self.raiz)
        }
    
    def _calcular_altura(self, nodo):
        if nodo is None:
            return 0
        if not nodo.hijos:
            return 1
        alturas = [self._calcular_altura(hijo) for hijo in nodo.hijos]
        return 1 + max(alturas)
    
    def _contar_nodos(self, nodo):
        if nodo is None:
            return 0
        total = 1
        for hijo in nodo.hijos:
            total += self._contar_nodos(hijo)
        return total
    
    def obtener_estructura_grafica(self):
        nodos = []
        aristas = []
        
        def recorrer(nodo):
            if not nodo:
                return
            
            try:
                id_actual = str(nodo.valor)
                
                nodos.append({
                    "id": id_actual,
                    "label": id_actual,
                    "color": {"background": "#10b981", "border": "#059669"}
                })
                
                if hasattr(nodo, 'hijos') and nodo.hijos:
                    for hijo in nodo.hijos:
                        if hijo:  # Verificar que el hijo no sea None
                            id_hijo = str(hijo.valor)
                            aristas.append({
                                "from": id_actual,
                                "to": id_hijo,
                                "arrows": "to",
                                "color": {"color": "#94a3b8"}
                            })
                            recorrer(hijo)
            except Exception as e:
                print(f"Error en recorrer: {e}")
                return
        
        if self.raiz:
            recorrer(self.raiz)
            
        return {"nodos": nodos, "aristas": aristas}
    
    def preorden(self, nodo=None):
        if nodo is None: nodo = self.raiz
        if not nodo: return []
        res = [nodo.valor]
        for h in nodo.hijos:
            res.extend(self.preorden(h))
        return res

    def postorden(self, nodo=None):
        if nodo is None: nodo = self.raiz
        if not nodo: return []
        res = []
        for h in nodo.hijos:
            res.extend(self.postorden(h))
        res.append(nodo.valor)
        return res

    def inorden(self, nodo=None):
        if nodo is None: nodo = self.raiz
        if not nodo: return []
        if not nodo.hijos: return [nodo.valor]
        res = self.inorden(nodo.hijos[0])
        res.append(nodo.valor)
        for h in nodo.hijos[1:]:
            res.extend(self.inorden(h))
        return res