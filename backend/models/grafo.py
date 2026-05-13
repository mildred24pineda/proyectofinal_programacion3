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
        
        # Grafo no dirigido: conexión en ambos sentidos
        if destino not in self.adj[origen]:
            self.adj[origen].append(destino)
        if origen not in self.adj[destino]:
            self.adj[destino].append(origen)
    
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
        # Dividir entre 2 porque el grafo es no dirigido y cada arista se cuenta dos veces
        total_aristas = sum(len(vecinos) for vecinos in self.adj.values()) // 2
        
        return {
            "total_nodos": total_nodos,
            "total_aristas": total_aristas
        }