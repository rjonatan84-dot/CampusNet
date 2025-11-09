class Vertex:
    """Representa un usuario en la red social CampusNet"""
    
    def __init__(self, user_id: str, name: str, role: str):
        """
        Inicializa un vértice (usuario).
        
        Args:
            user_id: Identificador único del usuario (string)
            name: Nombre del usuario
            role: Rol del usuario (estudiante, profesor, egresado)
        """
        self.user_id = user_id
        self.name = name
        self.role = role
    
    def __repr__(self):
        return f"Vertex(id={self.user_id}, name={self.name}, role={self.role})"
    
    def __eq__(self, other):
        if isinstance(other, Vertex):
            return self.user_id == other.user_id
        return False
    
    def __hash__(self):
        return hash(self.user_id)
