# Presentación: Productor-Consumidor con Semáforos
**Materia**: Programación Concurrente
**Tema**: Sincronización de Procesos (Unidad 3)

---

## Diapositiva 1: Portada
- **Título**: Centro Logístico Inteligente
- **Subtítulo**: Solución al Problema del Productor-Consumidor
- **Integrantes**: [Tu Nombre]
- **Institución**: Universidad Nacional de Río Negro

---

## Diapositiva 2: El Problema
- **Definición**: Dos procesos comparten un buffer finito.
- **Riesgos**: 
  - Race Conditions (condiciones de carrera).
  - Buffer Overflow (productor satura).
  - Buffer Underflow (consumidor lee vacío).
- **Solución**: Sincronización mediante semáforos.

---

## Diapositiva 3: Los Semáforos (Teoría)
- **Operaciones Atómicas**:
  - `P(S)` (Wait / Acquire): Decrementa S. Si S < 0, el proceso se bloquea.
  - `V(S)` (Signal / Release): Incrementa S. Despierta un proceso bloqueado.
- **Implementación en el Proyecto**:
  - `mutex`: Exclusión mutua (1).
  - `empty`: Espacios libres (Buffer Size).
  - `full`: Elementos listos (0).

---

## Diapositiva 4: Analogía Visual
- **Smart Logistics**:
  - **Robot**: Productor de paquetes.
  - **Cinta**: Buffer compartido.
  - **Camión**: Consumidor de carga.
- **Regla**: Solo un robot o camión puede tocar la cinta a la vez.

---

## Diapositiva 5: Arquitectura Técnica
- **Back-end**: Python (Multithreading).
- **Comunicación**: Flask-SocketIO para streaming de estados.
- **Front-end**: Dashboard dinámico con CSS Glassmorphism.

---

## Diapositiva 6: Conclusiones
- Los semáforos son una primitiva potente para evitar el caos en sistemas concurrentes.
- La visualización ayuda a entender los estados de "bloqueado" y "listo".
- ¡Gracias por su atención!
