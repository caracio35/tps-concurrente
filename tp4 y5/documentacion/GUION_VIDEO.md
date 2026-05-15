# Guion para el Video Explicativo (TP4 y TP5)

Este guion te servirá de guía para grabar tu video. Está dividido en secciones técnicas y demostrativas.

## Parte 1: Introducción (1 min)
- **Visual**: Mostrar la primera diapositiva de la presentación.
- **Voz**: "Hola, soy [Tu Nombre]. En este video voy a explicar la resolución de los TPs 4 y 5 de Programación Concurrente, donde abordamos el problema del Productor-Consumidor usando semáforos."
- **Concepto**: Menciona que el objetivo es coordinar procesos que comparten un recurso limitado (el buffer).

## Parte 2: Explicación de la Teoría (2 min)
- **Visual**: Diapositiva con los 3 semáforos (`mutex`, `empty`, `full`).
- **Puntos clave**:
  - Explicar qué es un semáforo (P y V / Acquire y Release).
  - Por qué usamos `mutex` para la exclusión mutua.
  - Por qué usamos `empty` y `full` para controlar el flujo (evitar desbordamiento o lectura de vacío).

## Parte 3: Demostración de Código - TP4 (2 min)
- **Visual**: Abrir `tp4_consola/productor_consumidor.py` en VS Code.
- **Voz**: "Aquí vemos la implementación pura en Python. Observen cómo usamos los métodos `.acquire()` y `.release()`. El Productor no puede avanzar si `empty` es cero, y el Consumidor espera si `full` es cero."
- **Acción**: Ejecutar el script en la terminal y mostrar los logs: "Ven cómo los hilos se turnan para entrar a la sección crítica."

## Parte 4: Demostración Visual - TP5 (3 min)
- **Visual**: Abrir el navegador en `localhost:5001`.
- **Voz**: "Para el TP5, integramos esta lógica en una aplicación web interactiva. Usamos Flask y WebSockets para que el front-end refleje exactamente lo que pasa en los hilos de Python."
- **Acción**: Clic en **Iniciar Simulación**.
- **Explicación**:
  - "Vean al **Robot Productor**: cuando la cinta se llena, los indicadores de semáforo cambian y el robot entra en estado bloqueado."
  - "Observen el **Camión Consumidor**: si no hay paquetes, el hilo se bloquea hasta que el productor libera una señal."
  - "El semáforo `mutex` parpadea en rojo/verde cada vez que alguien toca la cinta, asegurando que no haya colisiones."

## Parte 5: Cierre (30 seg)
- **Voz**: "Con esta solución demostramos no solo el dominio de la concurrencia, sino también cómo aplicarla en un entorno visual profesional. Gracias por su atención."

---

### Tips para la grabación:
1. Usa una herramienta como OBS Studio para grabar pantalla.
2. Si tienes webcam, ponla en una esquina para que sea más personal.
3. Habla despacio y resalta los términos técnicos: *Sección Crítica*, *Exclusión Mutua*, *Semáforos Contadores*.
