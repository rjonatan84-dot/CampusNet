from typing import List, Tuple
from models.graph import Graph
from models.vertex import Vertex
from views.console_view import ConsoleView


class CampusController:
    """Controlador principal que coordina la lógica de negocio"""
    
    def __init__(self):
        """Inicializa el controlador con un grafo vacío"""
        self.graph = Graph()
        self.view = ConsoleView()
    
    # ==================== CONSTRUCCIÓN DEL GRAFO ====================
    
    def build_initial_graph(self):
        """Construye el grafo inicial con usuarios y relaciones"""
        print("\n" + "="*60)
        print("CONSTRUCCIÓN DEL GRAFO INICIAL")
        print("="*60)
        
        # Crear 12 usuarios con roles variados
        users = [
            ("U001", "Ana García", "estudiante"),
            ("U002", "Carlos López", "profesor"),
            ("U003", "María Rodríguez", "estudiante"),
            ("U004", "Juan Martínez", "egresado"),
            ("U005", "Laura Sánchez", "profesor"),
            ("U006", "Pedro Gómez", "estudiante"),
            ("U007", "Sofia Díaz", "egresado"),
            ("U008", "Miguel Ángel", "estudiante"),
            ("U009", "Elena Fernández", "profesor"),
            ("U010", "Roberto Jiménez", "estudiante"),
            ("U011", "Daniela Morales", "egresado"),
            ("U012", "Francisco Ruiz", "profesor"),
        ]
        
        for user_id, name, role in users:
            vertex = Vertex(user_id, name, role)
            self.graph.add_vertex(vertex)
            print(f"[+] Usuario agregado: {user_id} - {name} ({role})")
        
        # Crear 18+ relaciones de seguimiento
        edges = [
            # Asegurar 2 usuarios con grado de salida >= 4
            ("U001", "U002"), ("U001", "U003"), ("U001", "U004"), ("U001", "U005"),  # U001: out_degree = 4
            ("U002", "U003"), ("U002", "U006"), ("U002", "U007"), ("U002", "U008"), ("U002", "U009"),  # U002: out_degree = 5
            
            # Relaciones adicionales
            ("U003", "U004"), ("U003", "U005"),
            ("U004", "U006"),
            ("U005", "U007"),
            ("U006", "U008"),
            ("U007", "U009"),
            
            # Crear un ciclo dirigido: U010 → U011 → U012 → U010
            ("U010", "U011"),
            ("U011", "U012"),
            ("U012", "U010"),
            
            # Asegurar 2 nodos sin seguidores (U008 y U009 no tienen entrada)
            # (ya están sin entrada en la configuración actual)
        ]
        
        for source_id, target_id in edges:
            if self.graph.add_edge(source_id, target_id):
                print(f"[+] Relación agregada: {source_id} -> {target_id}")
            else:
                print(f"[-] No se pudo agregar: {source_id} -> {target_id}")
        
        print("="*60 + "\n")
        
        # Mostrar la estructura del grafo
        self.view.print_adjacency_list(self.graph)
        self.view.print_graph_stats(self.graph)
    
    # ==================== RECORRIDOS ====================
    
    def execute_bfs_traversals(self):
        """Ejecuta BFS desde 3 usuarios distintos"""
        print("\n" + "="*60)
        print("RECORRIDOS BFS DESDE 3 USUARIOS")
        print("="*60)
        
        bfs_starts = ["U001", "U002", "U010"]
        
        for start_id in bfs_starts:
            if start_id in self.graph.vertices:
                order, count = self.graph.bfs(start_id)
                self.view.print_bfs_result(start_id, order, count)
        
        print("="*60 + "\n")
    
    def execute_dfs_traversal(self):
        """Ejecuta DFS completo del grafo"""
        print("\n" + "="*60)
        print("RECORRIDO DFS COMPLETO")
        print("="*60)
        
        order, cycles = self.graph.dfs()
        self.view.print_dfs_result(order, cycles)
        
        print("="*60 + "\n")
    
    # ==================== CONSULTAS SOCIALES ====================
    
    def get_users_without_followers(self) -> List[Tuple[str, str]]:
        """Obtiene usuarios sin seguidores (grado de entrada 0)"""
        users = []
        for vertex_id in self.graph.vertices:
            if self.graph.get_in_degree(vertex_id) == 0:
                vertex = self.graph.get_vertex(vertex_id)
                users.append((vertex_id, vertex.name))
        return users
    
    def get_influential_users(self, top_n: int = 5) -> List[Tuple[str, str, int]]:
        """Obtiene usuarios influyentes (mayor grado de entrada)"""
        users_data = []
        for vertex_id in self.graph.vertices:
            in_degree = self.graph.get_in_degree(vertex_id)
            vertex = self.graph.get_vertex(vertex_id)
            users_data.append((vertex_id, vertex.name, in_degree))
        
        # Ordenar por grado de entrada descendente
        users_data.sort(key=lambda x: x[2], reverse=True)
        return users_data[:top_n]
    
    def get_active_users(self, top_n: int = 5) -> List[Tuple[str, str, int]]:
        """Obtiene usuarios más activos (mayor grado de salida)"""
        users_data = []
        for vertex_id in self.graph.vertices:
            out_degree = self.graph.get_out_degree(vertex_id)
            vertex = self.graph.get_vertex(vertex_id)
            users_data.append((vertex_id, vertex.name, out_degree))
        
        # Ordenar por grado de salida descendente
        users_data.sort(key=lambda x: x[2], reverse=True)
        return users_data[:top_n]
    
    def check_reachability(self, source_id: str, target_id: str) -> bool:
        """Verifica si A puede llegar a B"""
        return self.graph.is_reachable(source_id, target_id)
    
    def execute_social_queries(self):
        """Ejecuta todas las consultas sociales"""
        print("\n" + "="*60)
        print("CONSULTAS SOCIALES")
        print("="*60)
        
        # Usuarios sin seguidores
        isolated = self.get_users_without_followers()
        self.view.print_isolated_users(isolated)
        
        # Usuarios influyentes
        influential = self.get_influential_users()
        self.view.print_influential_users(influential)
        
        # Usuarios más activos
        active = self.get_active_users()
        self.view.print_active_users(active)
        
        # Verificar alcanzabilidad
        print("\n--- Verificaciones de Alcanzabilidad ---")
        reachability_tests = [
            ("U001", "U008"),
            ("U010", "U010"),  # Ciclo
            ("U003", "U001"),  # No alcanzable
        ]
        
        for source, target in reachability_tests:
            is_reachable = self.check_reachability(source, target)
            self.view.print_reachability(source, target, is_reachable)
        
        print("="*60 + "\n")
    
    # ==================== OPERACIONES CRUD ====================
    
    def add_user(self, user_id: str, name: str, role: str) -> bool:
        """Agrega un nuevo usuario"""
        if user_id in self.graph.vertices:
            self.view.print_crud_operation(
                f"Agregar usuario {user_id}",
                False,
                f"El usuario {user_id} ya existe"
            )
            return False
        
        vertex = Vertex(user_id, name, role)
        success = self.graph.add_vertex(vertex)
        
        self.view.print_crud_operation(
            f"Agregar usuario {user_id}",
            success,
            f"{name} ({role})" if success else ""
        )
        
        return success
    
    def remove_user(self, user_id: str) -> bool:
        """Elimina un usuario"""
        if user_id not in self.graph.vertices:
            self.view.print_crud_operation(
                f"Eliminar usuario {user_id}",
                False,
                f"El usuario {user_id} no existe"
            )
            return False
        
        vertex = self.graph.get_vertex(user_id)
        success = self.graph.remove_vertex(user_id)
        
        self.view.print_crud_operation(
            f"Eliminar usuario {user_id}",
            success,
            f"{vertex.name}" if success else ""
        )
        
        return success
    
    def add_relationship(self, source_id: str, target_id: str) -> bool:
        """Agrega una relación de seguimiento"""
        if source_id not in self.graph.vertices:
            self.view.print_crud_operation(
                f"Agregar relacion {source_id} -> {target_id}",
                False,
                f"El usuario {source_id} no existe"
            )
            return False
        
        if target_id not in self.graph.vertices:
            self.view.print_crud_operation(
                f"Agregar relacion {source_id} -> {target_id}",
                False,
                f"El usuario {target_id} no existe"
            )
            return False
        
        success = self.graph.add_edge(source_id, target_id)
        
        self.view.print_crud_operation(
            f"Agregar relacion {source_id} -> {target_id}",
            success,
            "" if success else "La relacion ya existe"
        )
        
        return success
    
    def remove_relationship(self, source_id: str, target_id: str) -> bool:
        """Elimina una relación de seguimiento"""
        success = self.graph.remove_edge(source_id, target_id)
        
        self.view.print_crud_operation(
            f"Eliminar relacion {source_id} -> {target_id}",
            success,
            "" if success else "La relacion no existe"
        )
        
        return success
    
    def update_user(self, user_id: str, name: str = None, role: str = None) -> bool:
        """Actualiza el nombre o rol de un usuario"""
        if user_id not in self.graph.vertices:
            self.view.print_crud_operation(
                f"Actualizar usuario {user_id}",
                False,
                f"El usuario {user_id} no existe"
            )
            return False
        
        success = self.graph.update_vertex(user_id, name, role)
        
        updates = []
        if name:
            updates.append(f"nombre: {name}")
        if role:
            updates.append(f"rol: {role}")
        
        self.view.print_crud_operation(
            f"Actualizar usuario {user_id}",
            success,
            ", ".join(updates) if success else ""
        )
        
        return success
    
    def execute_crud_operations(self):
        """Ejecuta operaciones CRUD de demostración"""
        print("\n" + "="*60)
        print("OPERACIONES CRUD")
        print("="*60)
        
        # Agregar usuario
        self.add_user("U013", "Nuevo Usuario", "estudiante")
        
        # Agregar relación
        self.add_relationship("U013", "U001")
        
        # Actualizar usuario
        self.update_user("U013", name="Usuario Actualizado", role="profesor")
        
        # Mostrar estado actual
        self.view.print_all_users(self.graph)
        
        # Eliminar relación
        self.remove_relationship("U013", "U001")
        
        # Eliminar usuario
        self.remove_user("U013")
        
        print("="*60 + "\n")
    
    # ==================== EJECUCIÓN PRINCIPAL ====================
    
    def run(self):
        """Ejecuta el flujo completo de la aplicación"""
        print("\n" + "="*60)
        print("=" + " "*58 + "=")
        print("=" + "  BIENVENIDO A CAMPUSNET - RED SOCIAL ACADÉMICA  ".center(58) + "=")
        print("=" + " "*58 + "=")
        print("="*60)
        
        # 1. Construir el grafo
        self.build_initial_graph()
        
        # 2. Ejecutar recorridos
        self.execute_bfs_traversals()
        self.execute_dfs_traversal()
        
        # 3. Ejecutar consultas sociales
        self.execute_social_queries()
        
        # 4. Ejecutar operaciones CRUD
        self.execute_crud_operations()
        
        # 5. Mostrar estado final
        print("\n" + "="*60)
        print("ESTADO FINAL DEL GRAFO")
        print("="*60)
        self.view.print_adjacency_list(self.graph)
        self.view.print_graph_stats(self.graph)
        
        print("\n" + "="*60)
        print("=" + "  ¡EJECUCIÓN COMPLETADA EXITOSAMENTE!  ".center(58) + "=")
        print("="*60 + "\n")
