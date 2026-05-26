class Grafo:
    def __init__(self):
        self.adj = {}
    
    def agregar_nodo(self, nodo):
        if nodo not in self.adj:
            self.adj[nodo] = []
    
    def agregar_arista(self, origen, destino):
        if origen not in self.adj:
            self.agregar_nodo(origen)
        if destino not in self.adj:
            self.agregar_nodo(destino)
        
        # Grafo DIRIGIDO: (origen → destino)
     
        if destino not in self.adj[origen]:
            self.adj[origen].append(destino)
    
    def dfs(self, inicio):
        visitados = []
        self._dfs_recursivo(inicio, visitados)
        return visitados
    
    def _dfs_recursivo(self, nodo, visitados):
        if nodo not in visitados:
            visitados.append(nodo)
            for vecino in self.adj.get(nodo, []):
                self._dfs_recursivo(vecino, visitados)
    
    def bfs(self, inicio):
        visitados = []
        cola = [inicio]
        visitados.append(inicio)
        
        while cola:
            nodo = cola.pop(0)
            for vecino in self.adj.get(nodo, []):
                if vecino not in visitados:
                    visitados.append(vecino)
                    cola.append(vecino)
        return visitados
    
    def obtener_todos(self):
        # Retorna la lista de nodos y sus conexiones para el frontend
        nodos = list(self.adj.keys())
        aristas = []
        for nodo, vecinos in self.adj.items():
            for vecino in vecinos:
                if [vecino, nodo] not in aristas: # Evitar duplicados en aristas
                    aristas.append([nodo, vecino])
        
        return {"nodos": nodos, "aristas": aristas}
    
    def obtener_metricas(self):
        total_nodos = len(self.adj)
        # Contar aristas (grafo dirigido: no dividimos entre 2)
        total_aristas = sum(len(vecinos) for vecinos in self.adj.values())
        
        return {
            "total_nodos": total_nodos,
            "total_aristas": total_aristas
        }

    # Para visualización con Vis.js
    def obtener_estructura_grafica(self):
        """Retorna nodos y aristas en formato compatible con Vis.js"""
        nodos = []
        aristas = []
        
        # Crear nodos con estilo
        for nodo in self.adj.keys():
            nodos.append({
                'id': str(nodo),
                'label': str(nodo),
                'color': {
                    'background': '#3b82f6',
                    'border': '#2563eb',
                    'highlight': { 'background': '#f59e0b', 'border': '#d97706' }
                },
                'font': { 'size': 14, 'color': '#ffffff' }
            })
        
        # Crear aristas DIRIGIDAS con flechas
        for origen, destinos in self.adj.items():
            for destino in destinos:
                # Evitar duplicados
                if not any(e['from'] == str(origen) and e['to'] == str(destino) for e in aristas):
                    aristas.append({
                        'from': str(origen),
                        'to': str(destino),
                        'arrows': 'to',  # ← Flecha hacia el destino
                        'color': { 'color': '#64748b', 'highlight': '#60a5fa' },
                        'width': 2
                    })
        
        return { 'nodos': nodos, 'aristas': aristas }