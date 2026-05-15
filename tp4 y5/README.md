# Trabajos Prácticos: Programación Concurrente (TP4 y TP5)

Este proyecto soluciona el problema del Productor-Consumidor usando semáforos, bajo la temática de un **Centro Logístico Inteligente**.

## 📁 Estructura del Proyecto
- `tp4_consola/`: Contiene la lógica pura en Python para ejecutar en terminal.
- `tp5_visual/`: Contiene la aplicación web interactiva con Flask y Sockets.
- `documentacion/`: Incluye el plan del proyecto, guion para el video y base para la presentación.

## 🚀 Cómo ejecutarlo

### Requisitos previos
- Tener Python 3 instalado.
- Instalar las dependencias (solo para el TP5):
  ```bash
  pip install -r requirements.txt
  ```

### Ejecutar TP4 (Consola)
1. Abre una terminal en la carpeta `tp4_consola`.
2. Ejecuta:
   ```bash
   python productor_consumidor.py
   ```

### Ejecutar TP5 (Visualización)
1. Abre una terminal en la carpeta `tp5_visual`.
2. Ejecuta el servidor:
   ```bash
   python app.py
   ```
3. Abre tu navegador en: `http://localhost:5001`
4. Haz clic en **Iniciar Simulación**.

## 🎥 Grabación del Video
Consulta el archivo `documentacion/GUION_VIDEO.md` para ver los puntos clave que debes explicar durante la grabación.
