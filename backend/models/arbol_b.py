class NodoB:
    def __init__(self, grado):
        self.claves = []
        self.hijos = []
        self.es_hoja = True
        self.grado = grado  # Grado mínimo (t)

    def insertar_no_lleno(self, clave):
        i = len(self.claves) - 1
        if self.es_hoja:
            # Insertar en la posición correcta en la hoja
            self.claves.append(None)
            while i >= 0 and clave < self.claves[i]:
                self.claves[i + 1] = self.claves[i]
                i -= 1
            self.claves[i + 1] = clave
        else:
            # Encontrar el hijo donde se debe insertar
            while i >= 0 and clave < self.claves[i]:
                i -= 1
            i += 1
            
            if len(self.hijos[i].claves) == 2 * self.grado - 1:
                self.dividir_hijo(i, self.hijos[i])
                if clave > self.claves[i]:
                    i += 1
            self.hijos[i].insertar_no_lleno(clave)

    def dividir_hijo(self, i, y):
        z = NodoB(y.grado)
        z.es_hoja = y.es_hoja
        t = self.grado
        
        # Copiar la segunda mitad de las claves e hijos de y a z
        z.claves = y.claves[t : 2*t-1]
        if not y.es_hoja:
            z.hijos = y.hijos[t : 2*t]
        
        y.claves = y.claves[: t-1]
        if not y.es_hoja:
            y.hijos = y.hijos[: t]
        
        # Insertar y en la posición i del nodo padre
        self.hijos.insert(i + 1, z)
        self.claves.insert(i, y.claves.pop())

    def buscar(self, clave):
        i = 0
        while i < len(self.claves) and clave > self.claves[i]:
            i += 1
        
        if i < len(self.claves) and clave == self.claves[i]:
            return self
        
        if self.es_hoja:
            return None
        
        return self.hijos[i].buscar(clave)

    def obtener_estructura_json(self):
        # Convierte el nodo a un formato serializable para el frontend
        estructura = {
            "claves": self.claves,
            "hijos": []
        }
        if not self.es_hoja:
            for hijo in self.hijos:
                estructura["hijos"].append(hijo.obtener_estructura_json())
        return estructura


class ArbolB:
    def __init__(self, grado=3):
        self.raiz = NodoB(grado)
        self.grado = grado

    def insertar(self, clave):
        r = self.raiz
        if len(r.claves) == 2 * self.grado - 1:
            # Si la raíz está llena, crear una nueva raíz
            s = NodoB(self.grado)
            self.raiz = s
            s.es_hoja = False
            s.hijos.insert(0, r)
            s.dividir_hijo(0, r)
            s.insertar_no_lleno(clave)
        else:
            r.insertar_no_lleno(clave)

    def buscar(self, clave):
        return self.raiz.buscar(clave) is not None

    def obtener_todos(self):
        # Retorna una lista plana de todas las claves (recorrido inorden)
        resultado = []
        self._recorrer(self.raiz, resultado)
        return resultado

    def _recorrer(self, nodo, resultado):
        i = 0
        while i < len(nodo.claves):
            if not nodo.es_hoja:
                self._recorrer(nodo.hijos[i], resultado)
            resultado.append(nodo.claves[i])
            i += 1
        if not nodo.es_hoja:
            self._recorrer(nodo.hijos[i], resultado)

    def obtener_metricas(self):
        return {
            "altura": self._calcular_altura(self.raiz),
            "total_claves": len(self.obtener_todos()),
            "orden": self.grado
        }

    def _calcular_altura(self, nodo):
        if nodo.es_hoja:
            return 1
        return 1 + self._calcular_altura(nodo.hijos[0])

    def obtener_json(self):
        return self.raiz.obtener_estructura_json()