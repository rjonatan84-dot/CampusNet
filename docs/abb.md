Requiero el desarrollo de una aplicación usando fastapi donde simule una red social dirigida de usuarios académicos, llamada CampusNet.
Cada usuario puede seguir a otros usuarios, pero esa relación no necesariamente es recíproca.
 
Cada vértice representa un usuario (id, nombre, rol: estudiante, profesor o egresado).
Cada arista dirigida representa la acción de seguir (A → B significa que A sigue a B).
 
El módulo permitirá registrar usuarios y relaciones, recorrer la red desde distintos puntos, y analizar métricas de influencia o conectividad.
 
 
Lineamientos técnicos obligatorios
 
Arquitectura: MVC estricto,  crear la estructura de acuerdo a la arquitectura mvc
 
Model: clases Vertex, Edge y Graph con lista de adyacencia.
View: impresión en consola (lista de adyacencias y resultados de búsquedas).
Controller: secuencia de casos de uso y comunicación entre capas.
 
Tipo de grafo: dirigido.
 
Identificador único: cada vértice tiene un Id único (string o int).
 
Estructura recomendada: lista de adyacencia (Dictionary<string, List<string>>).
 
Duplicados: prohibidos (vértices y aristas).
 
Entrada principal:debe invocar únicamente al Controller (sin lógica de negocio en Main).
 
Debe compilar y ejecutar sin cambios adicionales. 
crear el README.
 
Casos de uso (Controller)
 
Construcción del grafo
 
Crear un grafo dirigido vacío.
Insertar al menos 12 usuarios con roles variados.
 
Insertar al menos 18 relaciones de seguimiento, asegurando:
 
al menos 2 usuarios con grado de salida ≥ 4,
al menos 1 ciclo dirigido (A → B → C → A),
al menos 2 nodos sin seguidores (grado de entrada 0).
 
Mostrar la estructura del grafo (lista de adyacencias) en consola.
 
Recorridos
 
Ejecutar BFS desde 3 usuarios distintos y mostrar:
 
orden de visita,
cantidad de vértices alcanzados.
 
Ejecutar DFS completo y mostrar:
 
orden de descubrimiento,
identificación de posibles ciclos (si los hay).
 
Consultas sociales
 
Usuarios sin seguidores (grado de entrada 0).
 
Usuarios influyentes (grado de entrada más alto).
 
Usuarios más activos (grado de salida más alto).
 
Verificar si A puede llegar a B (alcanzabilidad mediante BFS).
 
 
Operaciones CRUD
 
Agregar y eliminar usuarios.
 
Agregar y eliminar relaciones (dirigidas).
 
Actualizar nombre o rol de un usuario.
 
Tras cada operación, imprimir los cambios.
 
 
Penalizaciones:
 
Lógica de negocio en Main o View.
Duplicados aceptados sin control.
Consola dentro del Model.
Repositorio privado o que no compila.
 
 
Checklist de pruebas mínimas
 
Grafo dirigido con ≥12 vértices y ≥18 aristas.
 
Impresión de lista de adyacencia.
 
3 BFS y 1 DFS completos.
 
Consultas de usuarios influyentes, activos y aislados.
 
Al menos 1 ciclo dirigido detectable.
 
3 operaciones CRUD funcionales (agregar, eliminar, actualizar).
 
En el README.md deben incluir: 
            
Roles o responsabilidades específicas (ejemplo: lógica del grafo, vista, controlador).
 
Instrucciones para ejecutar el programa.
 
Evidencia de ejecución (capturas o ejemplos).
 
El repositorio debe compilar y ejecutarse sin cambios adicionales.
