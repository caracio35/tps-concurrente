const socket = io();

const logContainer = document.getElementById('log-container');
const robot = document.getElementById('robot-alfa');
const truck = document.getElementById('truck-v');
const truckBed = document.getElementById('truck-bed');
const worker = document.querySelector('.worker');
const belt = document.getElementById('belt');
const slots = document.querySelectorAll('.slot');

document.getElementById('start-btn').addEventListener('click', () => socket.emit('start_sim'));
document.getElementById('stop-btn').addEventListener('click', () => {
    socket.emit('stop_sim');
    resetUI();
});

socket.on('status_update', (data) => {
    if (data.phase) {
        document.getElementById('phase-display').textContent = data.phase;
    }
    updateSemaphores(data);
    handleAction(data);
});

socket.on('sim_reset', () => resetUI());

function updateSemaphores(data) {
    document.querySelector('#sem-mutex .sem-val').textContent = data.mutex;
    document.querySelector('#sem-mutex .light-indicator').className = `light-indicator ${data.mutex === 0 ? 'blocked' : 'active'}`;
    
    document.querySelector('#sem-empty .sem-val').textContent = data.empty;
    document.querySelector('#sem-empty .progress-bar').style.width = `${(data.empty / data.buffer_size) * 100}%`;
    
    document.querySelector('#sem-full .sem-val').textContent = data.full;
    document.querySelector('#sem-full .progress-bar').style.width = `${(data.full / data.buffer_size) * 100}%`;
}

function handleAction(data) {
    const { action, buffer_count, thread, item } = data;

    if (action === "armando_paquete") {
        robot.className = "robot working";
        robot.querySelector('.robot-status').textContent = "MANUFACTURING...";
    }

    if (action === "esperando_espacio") {
        if (data.empty === 0) {
            robot.className = "robot blocked";
            robot.querySelector('.robot-status').textContent = "BUFFER FULL";
            addLog(`⚠️ ${thread} bloqueado.`, "blocked");
        }
    }

    if (action === "producido") {
        robot.className = "robot";
        robot.querySelector('.robot-status').textContent = "PLACING...";
        updateBeltUI(buffer_count);
        addLog(`✅ ${thread} produjo ${item}`, "producido");
        triggerBelt();
    }

    if (action === "esperando_paquete") {
        worker.classList.remove('active');
    }

    if (action === "cargando_camion") {
        worker.classList.add('active');
        updateBeltUI(buffer_count);
        addPackageToTruck();
        addLog(`📦 ${thread} cargando camión.`, "consumido");
    }

    if (action === "camion_lleno") {
        addLog(`🚚 Camión lleno. Despachando...`, "system");
        truck.className = "truck-container leaving";
    }

    if (action === "nuevo_camion") {
        truckBed.innerHTML = '';
        truck.className = "truck-container arriving";
        setTimeout(() => truck.className = "truck-container entered", 50);
    }
}

function updateBeltUI(count) {
    slots.forEach((slot, index) => {
        if (index < count) {
            slot.classList.add('filled');
            slot.textContent = '📦';
        } else {
            slot.classList.remove('filled');
            slot.textContent = '';
        }
    });
}

function addPackageToTruck() {
    const mini = document.createElement('div');
    mini.className = 'mini-pkg';
    mini.textContent = '📦';
    truckBed.appendChild(mini);
}

function triggerBelt() {
    belt.classList.add('moving');
    setTimeout(() => belt.classList.remove('moving'), 500);
}

function resetUI() {
    slots.forEach(s => {
        s.classList.remove('filled');
        s.textContent = '';
    });
    truckBed.innerHTML = '';
    logContainer.innerHTML = '';
    robot.className = "robot";
    robot.querySelector('.robot-status').textContent = "IDLE";
    truck.className = "truck-container entered";
    worker.classList.remove('active');
    addLog("Simulación reiniciada.", "system");
    document.getElementById('phase-display').textContent = "ESPERANDO INICIO...";
}

function addLog(msg, type) {
    const div = document.createElement('div');
    div.className = `log-entry ${type}`;
    div.textContent = `[${new Date().toLocaleTimeString()}] ${msg}`;
    logContainer.prepend(div);
}
