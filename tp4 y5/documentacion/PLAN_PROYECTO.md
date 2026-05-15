# Plan del Proyecto: Smart Logistics Center

Este documento describe la arquitectura técnica y decisiones de diseño tomadas para la resolución de los Trabajos Prácticos 4 y 5.

## 1. Objetivos Técnicos
- Implementar el problema del **Productor-Consumidor** usando semáforos de Dijkstra.
- Demostrar el manejo de **Secciones Críticas** y **Exclusión Mutua**.
- Visualizar la concurrencia en tiempo real mediante una interfaz web moderna.

## 2. Arquitectura de Sincronización
Se han utilizado tres semáforos principales para coordinar los hilos:

| Semáforo | Tipo | Valor Inicial | Propósito |
| :--- | :--- | :--- | :--- |
| `mutex` | Binario | 1 | Garantiza que solo un hilo acceda al buffer a la vez. |
| `empty` | Contador | N (6) | Controla los espacios disponibles para producir. |
| `full` | Contador | 0 | Controla los elementos disponibles para consumir. |

### Lógica del Productor:
1. `empty.acquire()`: Si no hay espacio, se bloquea (Robot espera).
2. `mutex.acquire()`: Bloquea el acceso al buffer para otros hilos.
3. **Sección Crítica**: Añade paquete a la cinta.
4. `mutex.release()`: Libera el acceso.
5. `full.release()`: Incrementa el contador de elementos listos.

### Lógica del Consumidor:
1. `full.acquire()`: Si no hay paquetes, se bloquea (Camión espera).
2. `mutex.acquire()`: Bloquea el acceso al buffer.
3. **Sección Crítica**: Retira paquete de la cinta.
4. `mutex.release()`: Libera el acceso.
5. `empty.release()`: Incrementa el contador de espacios libres.

## 3. Stack Tecnológico
- **Back-end**: Python 3.x con `threading` y `Flask-SocketIO`.
- **Front-end**: HTML5, CSS3 (Glassmorphism), JavaScript Vanilla.
- **Comunicación**: WebSockets para actualización asíncrona bidireccional.

## 4. Conclusión
La separación entre la lógica concurrente en Python y la visualización en JS permite una simulación fidedigna, donde los hilos reales del sistema operativo dictan el ritmo de las animaciones.
