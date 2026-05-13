class NodoHash:
    def __init__(self, clave, valor):
        self.clave = clave
        self.valor = valor
        self.siguiente = None

class TablaHash:
    def __init__(self, capacidad=10):
        self.capacidad = capacidad
        self.tabla = [None] * capacidad
        self.tamaño = 0
    
    def _hash(self, clave):
        return hash(clave) % self.capacidad
    
    def insertar(self, clave, valor):
        indice = self._hash(clave)
        nuevo_nodo = NodoHash(clave, valor)
        
        if self.tabla[indice] is None:
            self.tabla[indice] = nuevo_nodo
            self.tamaño += 1
        else:
            actual = self.tabla[indice]
            while actual.siguiente and actual.clave != clave:
                actual = actual.siguiente
            
            if actual.clave == clave:
                actual.valor = valor  # Actualizar valor si la clave ya existe
            else:
                actual.siguiente = nuevo_nodo
                self.tamaño += 1
    
    def buscar(self, clave):
        indice = self._hash(clave)
        actual = self.tabla[indice]
        
        while actual:
            if actual.clave == clave:
                return actual.valor
            actual = actual.siguiente
        return None
    
    def eliminar(self, clave):
        indice = self._hash(clave)
        actual = self.tabla[indice]
        anterior = None
        
        while actual:
            if actual.clave == clave:
                if anterior is None:
                    self.tabla[indice] = actual.siguiente
                else:
                    anterior.siguiente = actual.siguiente
                self.tamaño -= 1
                return True
            anterior = actual
            actual = actual.siguiente
        return False
    
    def obtener_todos(self):
        elementos = []
        for i in range(self.capacidad):
            actual = self.tabla[i]
            while actual:
                elementos.append({"clave": actual.clave, "valor": actual.valor, "indice": i})
                actual = actual.siguiente
        return elementos
    
    def obtener_metricas(self):
        buckets_ocupados = sum(1 for bucket in self.tabla if bucket is not None)
        colisiones = self.tamaño - buckets_ocupados
        
        return {
            "capacidad": self.capacidad,
            "tamaño": self.tamaño,
            "factor_carga": self.tamaño / self.capacidad,
            "colisiones": colisiones,
            "buckets_ocupados": buckets_ocupados
        }
    