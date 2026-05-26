class Nodo:
    def __init__(self, dato):
        self.dato = dato
        self.siguiente = None

class Lista:
    def __init__(self):
        self.cabeza = None
        self.tamaño = 0

    def insertar(self, dato):
        nuevo_nodo = Nodo(dato)
        if self.cabeza is None:
            self.cabeza = nuevo_nodo
        else:
            actual = self.cabeza
            while actual.siguiente:
                actual = actual.siguiente
            actual.siguiente = nuevo_nodo
        self.tamaño += 1

    def obtener_todos(self):
        resultado = []
        actual = self.cabeza
        while actual:
            resultado.append(actual.dato)
            actual = actual.siguiente
        return resultado

    def obtener_metricas(self):
        return {
            "tamaño": self.tamaño,
            "vacia": self.cabeza is None
        }

    def buscar(self, dato):
        actual = self.cabeza
        while actual:
            if actual.dato == dato:
                return actual.dato
            actual = actual.siguiente
        return None

    def eliminar(self, dato):
        if self.cabeza is None: return None
        if self.cabeza.dato == dato:
            self.cabeza = self.cabeza.siguiente
            self.tamaño -= 1
            return dato
        
        actual = self.cabeza
        while actual.siguiente:
            if actual.siguiente.dato == dato:
                actual.siguiente = actual.siguiente.siguiente
                self.tamaño -= 1
                return dato
            actual = actual.siguiente
        return None

    def limpiar(self):
        self.cabeza = None
        self.tamaño = 0

    def obtener_estructura_grafica(self):
        nodos = []
        aristas = []
        actual = self.cabeza
        id_actual = 0
        
        while actual:
            nodos.append({
                "id": id_actual,
                "label": str(actual.dato),
                "color": {"background": "#10b981", "border": "#059669"}
            })
            
            if actual.siguiente:
                aristas.append({"from": id_actual, "to": id_actual + 1})
            
            actual = actual.siguiente
            id_actual += 1
            
        return {"nodos": nodos, "aristas": aristas}