class NodoB:
    def __init__(self, grado):
        self.claves = []
        self.hijos = []
        self.es_hoja = True
        self.grado = grado

    def insertar_no_lleno(self, clave):
        i = len(self.claves) - 1
        if self.es_hoja:
            self.claves.append(None)
            while i >= 0 and clave < self.claves[i]:
                self.claves[i + 1] = self.claves[i]
                i -= 1
            self.claves[i + 1] = clave
        else:
            while i >= 0 and clave < self.claves[i]: i -= 1
            i += 1
            if len(self.hijos[i].claves) == 2 * self.grado - 1:
                self.dividir_hijo(i, self.hijos[i])
                if clave > self.claves[i]: i += 1
            self.hijos[i].insertar_no_lleno(clave)

    def dividir_hijo(self, i, y):
        z = NodoB(y.grado)
        z.es_hoja = y.es_hoja
        t = self.grado
        
        # 1. El nuevo nodo 'z' se lleva la mitad derecha de las claves
        z.claves = y.claves[t:]
        if not y.es_hoja:
            z.hijos = y.hijos[t:]
            
        # 2. El nodo 'y' se queda con la mitad izquierda
        median = y.claves[t-1]
        y.claves = y.claves[:t-1]
        if not y.es_hoja:
            y.hijos = y.hijos[:t]
            
        # 3. Insertamos la mediana en el nodo padre (self)
        self.claves.insert(i, median)
        self.hijos.insert(i+1, z)

    def buscar(self, clave):
        i = 0
        while i < len(self.claves) and clave > self.claves[i]: i += 1
        if i < len(self.claves) and clave == self.claves[i]: return self
        if self.es_hoja: return None
        return self.hijos[i].buscar(clave)

    # MÉTODO DE VISUALIZACIÓN (CORREGIDO PARA FUNCIONAR DESDE EL NODO)
    def obtener_estructura_grafica(self):
        nodos = []
        aristas = []
        counter = [0]

        def recorrer(nodo, padre_id=None):
            current_id = counter[0]
            counter[0] += 1
            # Muestra las claves separadas por coma (ej: "10, 20")
            nodos.append({"id": current_id, "label": ", ".join(map(str, nodo.claves))})
            
            if padre_id is not None:
                aristas.append({"from": padre_id, "to": current_id})
            
            # Si no es hoja, recorre los hijos
            if not nodo.es_hoja:
                for hijo in nodo.hijos:
                    recorrer(hijo, current_id)

        # CORRECCIÓN: Inicia desde 'self' (este nodo), no desde 'self.raiz'
        recorrer(self) 
        return {"nodos": nodos, "aristas": aristas}

    def obtener_json(self):
        return self.obtener_estructura_grafica()


class ArbolB:
    def __init__(self, grado=3):
        # El grado mínimo t=3 significa orden 6 (2t-1 claves máx por nodo)
        self.raiz = NodoB(grado)
        self.grado = grado

    def insertar(self, clave):
        r = self.raiz
        if len(r.claves) == 2 * self.grado - 1:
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
        resultado = []
        self._recorrer(self.raiz, resultado)
        return resultado

    def _recorrer(self, nodo, resultado):
        i = 0
        while i < len(nodo.claves):
            if not nodo.es_hoja: self._recorrer(nodo.hijos[i], resultado)
            resultado.append(nodo.claves[i])
            i += 1
        if not nodo.es_hoja: self._recorrer(nodo.hijos[i], resultado)

    def preorden(self):
        return self._recorrer_preorden(self.raiz, [])

    def _recorrer_preorden(self, nodo, resultado):
        if nodo is None: return resultado
        resultado.extend(nodo.claves)
        if not nodo.es_hoja:
            for hijo in nodo.hijos:
                self._recorrer_preorden(hijo, resultado)
        return resultado

    def postorden(self):
        return self._recorrer_postorden(self.raiz, [])

    def _recorrer_postorden(self, nodo, resultado):
        if nodo is None: return resultado
        if not nodo.es_hoja:
            for hijo in nodo.hijos:
                self._recorrer_postorden(hijo, resultado)
        resultado.extend(nodo.claves)
        return resultado

    def inorden(self):
        return self.obtener_todos()

    # MÉTODO QUE CONECTA EL ÁRBOL CON LA VISUALIZACIÓN
    def obtener_estructura_grafica(self):
        if self.raiz:
            return self.raiz.obtener_estructura_grafica()
        return {"nodos": [], "aristas": []}

    def obtener_metricas(self):
        return {
            "altura": self._calcular_altura(self.raiz),
            "total_claves": len(self.obtener_todos()),
            "orden": self.grado
        }

    def _calcular_altura(self, nodo):
        if nodo.es_hoja: return 1
        return 1 + self._calcular_altura(nodo.hijos[0])