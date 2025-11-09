class Edge:
    """Representa una relación de seguimiento entre usuarios"""
    
    def __init__(self, source_id: str, target_id: str):
        """
        Inicializa una arista dirigida.
        
        Args:
            source_id: ID del usuario que sigue (origen)
            target_id: ID del usuario seguido (destino)
        """
        self.source_id = source_id
        self.target_id = target_id
    
    def __repr__(self):
        return f"Edge({self.source_id} → {self.target_id})"
    
    def __eq__(self, other):
        if isinstance(other, Edge):
            return self.source_id == other.source_id and self.target_id == other.target_id
        return False
    
    def __hash__(self):
        return hash((self.source_id, self.target_id))
