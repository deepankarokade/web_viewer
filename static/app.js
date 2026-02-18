// ===== Animated Counter =====
function animateCounter(elementId, target, duration = 1500) {
    const el = document.getElementById(elementId);
    const start = 0;
    const startTime = performance.now();

    function update(currentTime) {
        const elapsed = currentTime - startTime;
        const progress = Math.min(elapsed / duration, 1);

        // Ease out cubic
        const eased = 1 - Math.pow(1 - progress, 3);
        const current = Math.round(start + (target - start) * eased);

        el.textContent = current.toLocaleString();

        if (progress < 1) {
            requestAnimationFrame(update);
        }
    }

    requestAnimationFrame(update);
}

// ===== Clock =====
function updateClock() {
    const now = new Date();
    const options = {
        hour: '2-digit',
        minute: '2-digit',
        second: '2-digit',
        hour12: true
    };
    document.getElementById('clock').textContent = now.toLocaleTimeString('en-US', options);
}

// ===== Notification System =====
let notifTimeout;

function showNotification(title, body) {
    const notif = document.getElementById('notification');
    document.getElementById('notif-title').textContent = title;
    document.getElementById('notif-body').textContent = body;

    notif.classList.add('show');
    clearTimeout(notifTimeout);

    notifTimeout = setTimeout(() => {
        hideNotification();
    }, 4000);
}

function hideNotification() {
    document.getElementById('notification').classList.remove('show');
}

// ===== Floating Particles =====
function createParticles() {
    const container = document.getElementById('particles');
    const colors = ['#6366f1', '#a855f7', '#22c55e', '#3b82f6'];

    for (let i = 0; i < 30; i++) {
        const particle = document.createElement('div');
        particle.classList.add('particle');

        const size = Math.random() * 3 + 1;
        const color = colors[Math.floor(Math.random() * colors.length)];
        const left = Math.random() * 100;
        const duration = Math.random() * 15 + 10;
        const delay = Math.random() * 10;

        particle.style.cssText = `
            width: ${size}px;
            height: ${size}px;
            background: ${color};
            left: ${left}%;
            animation-duration: ${duration}s;
            animation-delay: ${delay}s;
            box-shadow: 0 0 ${size * 3}px ${color}40;
        `;

        container.appendChild(particle);
    }
}

// ===== Disable Right-Click (more app-like) =====
document.addEventListener('contextmenu', function (e) {
    e.preventDefault();
});

// ===== Disable Text Selection on double click =====
document.addEventListener('selectstart', function (e) {
    e.preventDefault();
});

// ===== Initialize =====
document.addEventListener('DOMContentLoaded', () => {
    createParticles();

    // Start clock
    updateClock();
    setInterval(updateClock, 1000);

    // Animate stats with a slight delay
    setTimeout(() => {
        animateCounter('stat1', 98);
        animateCounter('stat2', 247);
        animateCounter('stat3', 12);
    }, 600);
});
