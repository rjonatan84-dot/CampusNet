# CampusNet - Red Social Académica

## Descripción

**CampusNet** es una aplicación desarrollada en Python que simula una red social dirigida para usuarios académicos. Implementa un grafo dirigido donde cada usuario puede seguir a otros usuarios, pero esa relación no necesariamente es recíproca.

La aplicación permite:
- Registrar usuarios con roles variados (estudiante, profesor, egresado)
- Crear relaciones de seguimiento entre usuarios
- Analizar métricas de influencia y conectividad
- Realizar recorridos en el grafo (BFS, DFS)
- Ejecutar operaciones CRUD sobre usuarios y relaciones

---

## Arquitectura MVC

La aplicación sigue una arquitectura **MVC estricta** con separación clara de responsabilidades:

### **Model** (`models/`)
- **`vertex.py`**: Clase `Vertex` que representa un usuario con atributos:
  - `user_id`: Identificador único (string)
  - `name`: Nombre del usuario
  - `role`: Rol (estudiante, profesor, egresado)

- **`edge.py`**: Clase `Edge` que representa una relación dirigida entre usuarios:
  - `source_id`: Usuario que sigue
  - `target_id`: Usuario seguido

- **`graph.py`**: Clase `Graph` que implementa el grafo dirigido con:
  - Lista de adyacencia: `Dict[str, List[str]]`
  - Métodos para agregar/eliminar vértices y aristas
  - Algoritmos de recorrido (BFS, DFS)
  - Consultas de alcanzabilidad y grados

### **View** (`views/`)
- **`console_view.py`**: Clase `ConsoleView` responsable de:
  - Imprimir la lista de adyacencia
  - Mostrar resultados de recorridos (BFS, DFS)
  - Mostrar consultas sociales (usuarios influyentes, activos, aislados)
  - Imprimir resultados de operaciones CRUD
  - Mostrar estadísticas del grafo

### **Controller** (`controllers/`)
- **`campus_controller.py`**: Clase `CampusController` que coordina:
  - Construcción del grafo inicial
  - Ejecución de recorridos (BFS, DFS)
  - Consultas sociales
  - Operaciones CRUD
  - Flujo principal de la aplicación

### **Main** (`main.py`)
- Punto de entrada que invoca únicamente al `CampusController`
- Sin lógica de negocio

---

## Estructura del Proyecto

```
CampusNet/
├── models/
│   ├── __init__.py
│   ├── vertex.py          # Clase Vertex
│   ├── edge.py            # Clase Edge
│   └── graph.py           # Clase Graph
├── views/
│   ├── __init__.py
│   └── console_view.py    # Clase ConsoleView
├── controllers/
│   ├── __init__.py
│   └── campus_controller.py  # Clase CampusController
├── main.py                # Punto de entrada
├── requirements.txt       # Dependencias
└── README.md             # Este archivo
```

---

## Características Implementadas

### 1. **Construcción del Grafo**
- ✅ Grafo dirigido vacío
- ✅ 12 usuarios con roles variados (estudiante, profesor, egresado)
- ✅ 18+ relaciones de seguimiento
- ✅ 2 usuarios con grado de salida ≥ 4
- ✅ 1 ciclo dirigido (U010 → U011 → U012 → U010)
- ✅ 2 nodos sin seguidores (grado de entrada 0)

### 2. **Recorridos**
- ✅ **BFS**: 3 recorridos desde usuarios distintos
  - Orden de visita
  - Cantidad de vértices alcanzados
  
- ✅ **DFS**: Recorrido completo del grafo
  - Orden de descubrimiento
  - Identificación de ciclos

### 3. **Consultas Sociales**
- ✅ Usuarios sin seguidores (grado de entrada 0)
- ✅ Usuarios influyentes (mayor grado de entrada)
- ✅ Usuarios más activos (mayor grado de salida)
- ✅ Verificar alcanzabilidad (A puede llegar a B)

### 4. **Operaciones CRUD**
- ✅ Agregar usuarios
- ✅ Eliminar usuarios
- ✅ Agregar relaciones
- ✅ Eliminar relaciones
- ✅ Actualizar nombre o rol de usuario
- ✅ Impresión de cambios tras cada operación

### 5. **Validaciones**
- ✅ No se permiten vértices duplicados
- ✅ No se permiten aristas duplicadas
- ✅ No se permiten auto-loops
- ✅ Validación de existencia de vértices antes de crear aristas

---

## Requisitos

- Python 3.8 o superior
- Dependencias listadas en `requirements.txt`

---

## Instalación y Ejecución

### 1. Clonar o descargar el proyecto
```bash
cd CampusNet
```

### 2. Instalar dependencias (opcional, no requeridas para la ejecución básica)
```bash
pip install -r requirements.txt
```

### 3. Ejecutar la aplicación
```bash
python main.py
```

---

## Salida Esperada

Al ejecutar `python main.py`, la aplicación mostrará:

1. **Construcción del Grafo**
   - Confirmación de creación de 12 usuarios
   - Confirmación de creación de 18+ relaciones
   - Lista de adyacencia completa
   - Estadísticas del grafo

2. **Recorridos BFS**
   - 3 recorridos desde usuarios distintos
   - Orden de visita y cantidad de vértices alcanzados

3. **Recorrido DFS**
   - Orden de descubrimiento
   - Ciclos detectados

4. **Consultas Sociales**
   - Usuarios sin seguidores
   - Usuarios influyentes (top 5)
   - Usuarios más activos (top 5)
   - Verificaciones de alcanzabilidad

5. **Operaciones CRUD**
   - Agregar usuario
   - Agregar relación
   - Actualizar usuario
   - Eliminar relación
   - Eliminar usuario

6. **Estado Final**
   - Lista de adyacencia actualizada
   - Estadísticas finales del grafo

---

## Ejemplo de Ejecución

```
████████████████████████████████████████████████████████████
█                                                          █
█   BIENVENIDO A CAMPUSNET - RED SOCIAL ACADÉMICA         █
█                                                          █
████████████████████████████████████████████████████████████

============================================================
CONSTRUCCIÓN DEL GRAFO INICIAL
============================================================
✓ Usuario agregado: U001 - Ana García (estudiante)
✓ Usuario agregado: U002 - Carlos López (profesor)
...
✓ Relación agregada: U001 → U002
...

============================================================
LISTA DE ADYACENCIA DEL GRAFO
============================================================
U001 (Ana García - estudiante) → [U002, U003, U004, U005]
U002 (Carlos López - profesor) → [U003, U006, U007, U008, U009]
...

============================================================
ESTADÍSTICAS DEL GRAFO
============================================================
Total de usuarios: 12
Total de relaciones: 18
============================================================

============================================================
RECORRIDOS BFS DESDE 3 USUARIOS
============================================================

--- BFS desde usuario U001 ---
Orden de visita: U001 → U002 → U003 → U004 → U005 → ...
Vértices alcanzados: 8

--- BFS desde usuario U002 ---
Orden de visita: U002 → U003 → U006 → U007 → U008 → ...
Vértices alcanzados: 7

--- BFS desde usuario U010 ---
Orden de visita: U010 → U011 → U012 → ...
Vértices alcanzados: 3

============================================================
RECORRIDO DFS COMPLETO
============================================================

--- DFS Completo ---
Orden de descubrimiento: U001 → U002 → U003 → U004 → ...
Ciclos detectados: 1
  • U012 → U010

...

✓ ÉXITO: Agregar usuario U013
  Nuevo Usuario (estudiante)

✓ ÉXITO: Agregar relación U013 → U001

✓ ÉXITO: Actualizar usuario U013
  nombre: Usuario Actualizado, rol: profesor

✓ ÉXITO: Eliminar relación U013 → U001

✓ ÉXITO: Eliminar usuario U013

████████████████████████████████████████████████████████████
█   ¡EJECUCIÓN COMPLETADA EXITOSAMENTE!                   █
████████████████████████████████████████████████████████████
```

---

## Casos de Uso Implementados

### Caso 1: Construcción del Grafo
```python
controller = CampusController()
controller.build_initial_graph()
```

### Caso 2: Recorridos
```python
controller.execute_bfs_traversals()
controller.execute_dfs_traversal()
```

### Caso 3: Consultas Sociales
```python
isolated_users = controller.get_users_without_followers()
influential_users = controller.get_influential_users()
active_users = controller.get_active_users()
is_reachable = controller.check_reachability("U001", "U008")
```

### Caso 4: Operaciones CRUD
```python
controller.add_user("U013", "Nuevo Usuario", "estudiante")
controller.add_relationship("U013", "U001")
controller.update_user("U013", name="Actualizado", role="profesor")
controller.remove_relationship("U013", "U001")
controller.remove_user("U013")
```

---

## Validaciones y Restricciones

1. **Duplicados prohibidos**: No se pueden agregar vértices o aristas duplicadas
2. **Auto-loops prohibidos**: Un usuario no puede seguirse a sí mismo
3. **Vértices requeridos**: No se puede crear una arista si los vértices no existen
4. **Identificadores únicos**: Cada usuario tiene un ID único (string)
5. **Roles válidos**: estudiante, profesor, egresado

---

## Responsabilidades por Capa

| Capa | Responsabilidad |
|------|-----------------|
| **Model** | Lógica de datos, estructura del grafo, algoritmos (BFS, DFS) |
| **View** | Formateo e impresión de datos en consola |
| **Controller** | Orquestación de casos de uso, comunicación entre capas |
| **Main** | Invocación del controlador únicamente |

---

## Autor

Jonatan Riascos 


