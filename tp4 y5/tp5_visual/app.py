import os
os.environ['EVENTLET_HUB'] = 'poll' 

# pyrefly: ignore [missing-import]
import eventlet 
eventlet.monkey_patch()

# pyrefly: ignore [missing-import]
from flask import Flask, render_template
from flask_socketio import SocketIO, emit
import threading
import random
import time

app = Flask(__name__)
app.config['SECRET_KEY'] = 'logistics_secret'
socketio = SocketIO(app, cors_allowed_origins="*", async_mode='eventlet')

# PARÁMETROS
BUFFER_SIZE = 6
TRUCK_CAPACITY = 4
buffer = []
truck_count = 0
sim_running = False

# VELOCIDADES DINÁMICAS (Cambiadas por el Gestor de Fases)
prod_delay = 1.0
cons_delay = 1.0
phase_name = "Iniciando..."

# SEMÁFOROS
mutex = threading.Semaphore(1)
empty = threading.Semaphore(BUFFER_SIZE)
full = threading.Semaphore(0)

def send_status(action, item=None, thread_name=None):
    socketio.emit('status_update', {
        'action': action,
        'item': item,
        'buffer_count': len(buffer),
        'buffer_size': BUFFER_SIZE,
        'mutex': mutex._value,
        'empty': empty._value,
        'full': full._value,
        'thread': thread_name,
        'truck_count': truck_count,
        'truck_capacity': TRUCK_CAPACITY,
        'phase': phase_name
    })

def phase_manager():
    global prod_delay, cons_delay, phase_name, sim_running, truck_count
    while sim_running:
        # FASE 1: CINTA VACÍA (Robot lento, Consumo rápido)
        phase_name = "MODO: CINTA VACÍA (Camión espera al Robot)"
        prod_delay = 4.0
        cons_delay = 0.5
        send_status("cambio_fase")
        socketio.sleep(20)
        
        if not sim_running: break

        # FASE 2: FLUJO NORMAL (Equilibrado)
        phase_name = "MODO: FLUJO NORMAL"
        prod_delay = 1.5
        cons_delay = 1.5
        send_status("cambio_fase")
        socketio.sleep(20)

        if not sim_running: break

        # FASE 3: CINTA LLENA (Robot rápido, Camión lento/ausente)
        phase_name = "MODO: CINTA LLENA (Robot espera espacio)"
        prod_delay = 0.5
        cons_delay = 6.0
        send_status("cambio_fase")
        socketio.sleep(20)

def productor_task(name):
    global sim_running, prod_delay
    while sim_running:
        item_id = random.randint(100, 999)
        send_status("armando_paquete", thread_name=name)
        socketio.sleep(prod_delay) # Delay dinámico
        
        send_status("esperando_espacio", thread_name=name)
        empty.acquire()
        mutex.acquire()
        
        item = f"P-{item_id}"
        buffer.append(item)
        send_status("producido", item=item, thread_name=name)
        
        mutex.release()
        full.release()
        socketio.sleep(0.5)

def consumidor_task(name):
    global sim_running, truck_count, cons_delay
    while sim_running:
        send_status("esperando_paquete", thread_name=name)
        full.acquire()
        mutex.acquire()
        
        item = buffer.pop(0)
        send_status("cargando_camion", item=item, thread_name=name)
        
        mutex.release()
        empty.release()
        
        socketio.sleep(cons_delay) # Delay dinámico
        truck_count += 1
        
        if truck_count >= TRUCK_CAPACITY:
            send_status("camion_lleno", thread_name=name)
            socketio.sleep(4)
            truck_count = 0
            send_status("nuevo_camion", thread_name=name)

@app.route('/')
def index():
    return render_template('index.html')

@socketio.on('start_sim')
def handle_start():
    global sim_running, truck_count, buffer, mutex, empty, full
    if not sim_running:
        buffer = []
        truck_count = 0
        mutex = threading.Semaphore(1)
        empty = threading.Semaphore(BUFFER_SIZE)
        full = threading.Semaphore(0)
        sim_running = True
        
        socketio.start_background_task(phase_manager)
        socketio.start_background_task(productor_task, "Robot-Alfa")
        socketio.start_background_task(consumidor_task, "Operario-1")
        print("INFO: Simulación Dinámica Iniciada")

@socketio.on('stop_sim')
def handle_stop():
    global sim_running
    sim_running = False
    print("INFO: Simulación Detenida")
    socketio.emit('sim_reset')

if __name__ == '__main__':
    socketio.run(app, debug=True, port=5001)
