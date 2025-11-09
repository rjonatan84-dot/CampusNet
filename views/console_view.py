from typing import List, Tuple, Dict
from models.graph import Graph
from models.vertex import Vertex


class ConsoleView:
    """Vista para imprimir información del grafo en consola"""
    
    @staticmethod
    def print_adjacency_list(graph: Graph):
        """Imprime la lista de adyacencia del grafo"""
        print("\n" + "="*60)
        print("LISTA DE ADYACENCIA DEL GRAFO")
        print("="*60)
        
        for vertex_id in sorted(graph.adjacency_list.keys()):
            vertex = graph.get_vertex(vertex_id)
            neighbors = graph.adjacency_list[vertex_id]
            
            if neighbors:
                neighbors_str = ", ".join(neighbors)
                print(f"{vertex_id} ({vertex.name} - {vertex.role}) -> [{neighbors_str}]")
            else:
                print(f"{vertex_id} ({vertex.name} - {vertex.role}) -> []")
        
        print("="*60 + "\n")
    
    @staticmethod
    def print_graph_stats(graph: Graph):
        """Imprime estadísticas generales del grafo"""
        print("\n" + "="*60)
        print("ESTADÍSTICAS DEL GRAFO")
        print("="*60)
        print(f"Total de usuarios: {graph.get_vertex_count()}")
        print(f"Total de relaciones: {graph.get_edge_count()}")
        print("="*60 + "\n")
    
    @staticmethod
    def print_bfs_result(start_id: str, order: List[str], count: int):
        """Imprime el resultado de un BFS"""
        print(f"\n--- BFS desde usuario {start_id} ---")
        print(f"Orden de visita: {' -> '.join(order) if order else 'Ninguno'}")
        print(f"Vertices alcanzados: {count}")
    
    @staticmethod
    def print_dfs_result(order: List[str], cycles: List[Tuple[str, str]]):
        """Imprime el resultado de un DFS"""
        print(f"\n--- DFS Completo ---")
        print(f"Orden de descubrimiento: {' -> '.join(order) if order else 'Ninguno'}")
        
        if cycles:
            print(f"Ciclos detectados: {len(cycles)}")
            for source, target in cycles:
                print(f"  * {source} -> {target}")
        else:
            print("Ciclos detectados: Ninguno")
    
    @staticmethod
    def print_influential_users(users_data: List[Tuple[str, str, int]]):
        """Imprime usuarios influyentes (mayor grado de entrada)"""
        print("\n" + "="*60)
        print("USUARIOS INFLUYENTES (Mayor grado de entrada)")
        print("="*60)
        
        if not users_data:
            print("No hay usuarios influyentes.")
        else:
            for user_id, name, in_degree in users_data:
                print(f"{user_id} ({name}): {in_degree} seguidores")
        
        print("="*60 + "\n")
    
    @staticmethod
    def print_active_users(users_data: List[Tuple[str, str, int]]):
        """Imprime usuarios activos (mayor grado de salida)"""
        print("\n" + "="*60)
        print("USUARIOS MÁS ACTIVOS (Mayor grado de salida)")
        print("="*60)
        
        if not users_data:
            print("No hay usuarios activos.")
        else:
            for user_id, name, out_degree in users_data:
                print(f"{user_id} ({name}): sigue a {out_degree} usuarios")
        
        print("="*60 + "\n")
    
    @staticmethod
    def print_isolated_users(users_data: List[Tuple[str, str]]):
        """Imprime usuarios sin seguidores (grado de entrada 0)"""
        print("\n" + "="*60)
        print("USUARIOS SIN SEGUIDORES (Grado de entrada = 0)")
        print("="*60)
        
        if not users_data:
            print("No hay usuarios sin seguidores.")
        else:
            for user_id, name in users_data:
                print(f"{user_id} ({name})")
        
        print("="*60 + "\n")
    
    @staticmethod
    def print_reachability(source_id: str, target_id: str, is_reachable: bool):
        """Imprime el resultado de alcanzabilidad"""
        result = "SI" if is_reachable else "NO"
        print(f"\n[Alcanzabilidad] Puede {source_id} llegar a {target_id}? {result}")
    
    @staticmethod
    def print_crud_operation(operation: str, success: bool, message: str = ""):
        """Imprime el resultado de una operación CRUD"""
        status = "[OK] EXITO" if success else "[ERROR]"
        print(f"\n{status}: {operation}")
        if message:
            print(f"  {message}")
    
    @staticmethod
    def print_all_users(graph: Graph):
        """Imprime todos los usuarios del grafo"""
        print("\n" + "="*60)
        print("LISTA DE USUARIOS")
        print("="*60)
        
        vertices = graph.get_all_vertices()
        if not vertices:
            print("No hay usuarios registrados.")
        else:
            for vertex in sorted(vertices, key=lambda v: v.user_id):
                in_degree = graph.get_in_degree(vertex.user_id)
                out_degree = graph.get_out_degree(vertex.user_id)
                print(f"{vertex.user_id}: {vertex.name} ({vertex.role})")
                print(f"   Seguidores: {in_degree}, Sigue a: {out_degree}")
        
        print("="*60 + "\n")
