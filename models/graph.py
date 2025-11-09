from typing import Dict, List, Set, Tuple
from models.vertex import Vertex
from models.edge import Edge


class Graph:
    """Representa un grafo dirigido con lista de adyacencia"""
    
    def __init__(self):
        """Inicializa un grafo vacío"""
        self.vertices: Dict[str, Vertex] = {}
        self.adjacency_list: Dict[str, List[str]] = {}
        self.edges: Set[Tuple[str, str]] = set()
    
    def add_vertex(self, vertex: Vertex) -> bool:
        """
        Agrega un vértice al grafo.
        
        Args:
            vertex: Objeto Vertex a agregar
            
        Returns:
            True si se agregó exitosamente, False si ya existe
        """
        if vertex.user_id in self.vertices:
            return False
        
        self.vertices[vertex.user_id] = vertex
        self.adjacency_list[vertex.user_id] = []
        return True
    
    def remove_vertex(self, user_id: str) -> bool:
        """
        Elimina un vértice y todas sus aristas asociadas.
        
        Args:
            user_id: ID del usuario a eliminar
            
        Returns:
            True si se eliminó exitosamente, False si no existe
        """
        if user_id not in self.vertices:
            return False
        
        # Eliminar todas las aristas que apunten a este vértice
        for source_id in self.adjacency_list:
            if user_id in self.adjacency_list[source_id]:
                self.adjacency_list[source_id].remove(user_id)
                self.edges.discard((source_id, user_id))
        
        # Eliminar el vértice
        del self.vertices[user_id]
        del self.adjacency_list[user_id]
        
        return True
    
    def add_edge(self, source_id: str, target_id: str) -> bool:
        """
        Agrega una arista dirigida entre dos vértices.
        
        Args:
            source_id: ID del usuario que sigue
            target_id: ID del usuario seguido
            
        Returns:
            True si se agregó exitosamente, False si ya existe o vértices no existen
        """
        if source_id not in self.vertices or target_id not in self.vertices:
            return False
        
        if source_id == target_id:  # No permitir auto-loops
            return False
        
        if (source_id, target_id) in self.edges:
            return False
        
        self.adjacency_list[source_id].append(target_id)
        self.edges.add((source_id, target_id))
        return True
    
    def remove_edge(self, source_id: str, target_id: str) -> bool:
        """
        Elimina una arista dirigida.
        
        Args:
            source_id: ID del usuario que sigue
            target_id: ID del usuario seguido
            
        Returns:
            True si se eliminó exitosamente, False si no existe
        """
        if (source_id, target_id) not in self.edges:
            return False
        
        self.adjacency_list[source_id].remove(target_id)
        self.edges.discard((source_id, target_id))
        return True
    
    def get_vertex(self, user_id: str) -> Vertex:
        """Obtiene un vértice por su ID"""
        return self.vertices.get(user_id)
    
    def update_vertex(self, user_id: str, name: str = None, role: str = None) -> bool:
        """
        Actualiza el nombre o rol de un usuario.
        
        Args:
            user_id: ID del usuario
            name: Nuevo nombre (opcional)
            role: Nuevo rol (opcional)
            
        Returns:
            True si se actualizó exitosamente, False si no existe
        """
        if user_id not in self.vertices:
            return False
        
        if name:
            self.vertices[user_id].name = name
        if role:
            self.vertices[user_id].role = role
        
        return True
    
    def get_in_degree(self, user_id: str) -> int:
        """Calcula el grado de entrada (seguidores)"""
        if user_id not in self.vertices:
            return 0
        
        count = 0
        for source_id in self.adjacency_list:
            if user_id in self.adjacency_list[source_id]:
                count += 1
        return count
    
    def get_out_degree(self, user_id: str) -> int:
        """Calcula el grado de salida (usuarios seguidos)"""
        if user_id not in self.vertices:
            return 0
        
        return len(self.adjacency_list[user_id])
    
    def get_followers(self, user_id: str) -> List[str]:
        """Obtiene la lista de usuarios que siguen a este usuario"""
        if user_id not in self.vertices:
            return []
        
        followers = []
        for source_id in self.adjacency_list:
            if user_id in self.adjacency_list[source_id]:
                followers.append(source_id)
        return followers
    
    def get_following(self, user_id: str) -> List[str]:
        """Obtiene la lista de usuarios que este usuario sigue"""
        if user_id not in self.vertices:
            return []
        
        return self.adjacency_list[user_id].copy()
    
    def bfs(self, start_id: str) -> Tuple[List[str], int]:
        """
        Realiza un recorrido BFS desde un nodo inicial.
        
        Args:
            start_id: ID del usuario inicial
            
        Returns:
            Tupla con (orden de visita, cantidad de vértices alcanzados)
        """
        if start_id not in self.vertices:
            return [], 0
        
        visited = set()
        queue = [start_id]
        order = []
        
        while queue:
            node = queue.pop(0)
            if node not in visited:
                visited.add(node)
                order.append(node)
                
                for neighbor in self.adjacency_list[node]:
                    if neighbor not in visited:
                        queue.append(neighbor)
        
        return order, len(visited)
    
    def dfs(self, start_id: str = None) -> Tuple[List[str], List[Tuple[str, str]]]:
        """
        Realiza un recorrido DFS completo del grafo.
        
        Args:
            start_id: ID del usuario inicial (si es None, inicia desde el primer vértice)
            
        Returns:
            Tupla con (orden de descubrimiento, ciclos detectados)
        """
        visited = set()
        rec_stack = set()
        order = []
        cycles = []
        
        def dfs_util(node):
            visited.add(node)
            rec_stack.add(node)
            order.append(node)
            
            for neighbor in self.adjacency_list[node]:
                if neighbor not in visited:
                    dfs_util(neighbor)
                elif neighbor in rec_stack:
                    # Ciclo detectado
                    cycles.append((node, neighbor))
        
        # Si se especifica un inicio, comenzar desde ahí
        if start_id and start_id in self.vertices:
            dfs_util(start_id)
        
        # Procesar nodos no visitados
        for vertex_id in self.vertices:
            if vertex_id not in visited:
                dfs_util(vertex_id)
        
        return order, cycles
    
    def is_reachable(self, source_id: str, target_id: str) -> bool:
        """
        Verifica si hay un camino desde source a target (alcanzabilidad).
        
        Args:
            source_id: ID del usuario origen
            target_id: ID del usuario destino
            
        Returns:
            True si target es alcanzable desde source
        """
        if source_id not in self.vertices or target_id not in self.vertices:
            return False
        
        visited = set()
        queue = [source_id]
        
        while queue:
            node = queue.pop(0)
            if node == target_id:
                return True
            
            if node not in visited:
                visited.add(node)
                for neighbor in self.adjacency_list[node]:
                    if neighbor not in visited:
                        queue.append(neighbor)
        
        return False
    
    def get_all_vertices(self) -> List[Vertex]:
        """Retorna todos los vértices del grafo"""
        return list(self.vertices.values())
    
    def get_vertex_count(self) -> int:
        """Retorna la cantidad de vértices"""
        return len(self.vertices)
    
    def get_edge_count(self) -> int:
        """Retorna la cantidad de aristas"""
        return len(self.edges)
