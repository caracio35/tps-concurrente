import threading
import time
import random
import logging

# Configuración de logs para ver la concurrencia claramente
logging.basicConfig(level=logging.INFO, format='%(threadName)s: %(message)s')

# PARÁMETROS DEL SISTEMA
BUFFER_SIZE = 5  # Tamaño de la cinta transportadora
MAX_ITEMS = 10    # Cuántos paquetes se procesarán en total para la demo

# RECURSOS COMPARTIDOS
buffer = []

# SEMÁFOROS (Teoría Unidad 3)
# mutex: Exclusión mutua para acceder al buffer (binario)
mutex = threading.Semaphore(1)
# empty: Cuenta los espacios vacíos (inicializado en N)
empty = threading.Semaphore(BUFFER_SIZE)
# full: Cuenta los elementos disponibles (inicializado en 0)
full = threading.Semaphore(0)

class Productor(threading.Thread):
    def __init__(self, name):
        super().__init__(name=name)
        
    def run(self):
        for i in range(MAX_ITEMS):
            item = f"Paquete-{random.randint(100, 999)}"
            
            # P(empty) - Esperar si no hay espacio
            logging.info(f"Esperando espacio vacío... (empty={empty._value})")
            empty.acquire()
            
            # P(mutex) - Bloquear acceso al buffer
            mutex.acquire()
            
            # SECCIÓN CRÍTICA: Añadir a la cinta
            buffer.append(item)
            logging.info(f"✅ PRODUCIDO: {item} | Cinta: {len(buffer)}/{BUFFER_SIZE}")
            
            # V(mutex) - Liberar acceso
            mutex.release()
            
            # V(full) - Avisar que hay un nuevo elemento
            full.release()
            
            # Simular tiempo de producción
            time.sleep(random.uniform(0.5, 1.5))

class Consumidor(threading.Thread):
    def __init__(self, name):
        super().__init__(name=name)
        
    def run(self):
        for i in range(MAX_ITEMS):
            # P(full) - Esperar si la cinta está vacía
            logging.info(f"Esperando paquetes... (full={full._value})")
            full.acquire()
            
            # P(mutex) - Bloquear acceso al buffer
            mutex.acquire()
            
            # SECCIÓN CRÍTICA: Retirar de la cinta
            item = buffer.pop(0)
            logging.info(f"📦 CONSUMIDO: {item} | Cinta: {len(buffer)}/{BUFFER_SIZE}")
            
            # V(mutex) - Liberar acceso
            mutex.release()
            
            # V(empty) - Avisar que hay un espacio libre
            empty.release()
            
            # Simular tiempo de consumo (carga al camión)
            time.sleep(random.uniform(1.0, 2.5))

if __name__ == "__main__":
    logging.info("--- INICIANDO SIMULACIÓN SMART LOGISTICS (TP4) ---")
    
    p = Productor("Robot-Productor")
    c = Consumidor("Camion-Consumidor")
    
    p.start()
    c.start()
    
    p.join()
    c.join()
    
    logging.info("--- SIMULACIÓN FINALIZADA ---")
