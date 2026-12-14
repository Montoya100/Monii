import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(page_title="Nuestra Historia", page_icon="👾", layout="centered")

# --- PERSONALIZA AQUÍ TUS DATOS ---
NOMBRE_JUGADOR_1 = "Joel"
NOMBRE_JUGADOR_2 = "Mónica"
PREGUNTA_QUIZ = "¿En qué mes fue nuestra primera salida?"
OPCIONES_QUIZ = ["Febrero", "Noviembre", "Octubre", "Diciembre"]
RESPUESTA_CORRECTA = "Noviembre"
RECUERDO_TEXTO = "Ese día supe que quería pasar todos mis niveles contigo."
URL_FOTO = "https://raw.githubusercontent.com/Montoya100/Monii/main/image.jpg"
CARTA_FINAL = (
    "Gracias por ser mi mejor equipo en esta aventura. "
    "No importa qué tan difícil se ponga el juego, siempre te elijo como mi persona favorita."
)
PREGUNTA_PRINCIPAL = "¿Te gustaría ir a Honey conmigo?"
PREGUNTA_DETALLE = "(Cascadas, bosque, puentes colgantes y muchas risas)"
# ----------------------------------

# Estilo Retro Pixel Art + Limpieza total de UI + Sin scroll
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Press+Start+2P&display=swap');

/* Ocultar barra superior de Streamlit (Share, GitHub, menú, etc.) */
header[data-testid="stHeader"],
[data-testid="stToolbar"],
[data-testid="stDecoration"],
#MainMenu,
footer {
    display: none !important;
    visibility: hidden !important;
}

/* Compactar márgenes para que quepa en una sola pantalla sin scroll */
.block-container {
    padding-top: 0.7rem !important;
    padding-bottom: 0.5rem !important;
    padding-left: 0.8rem !important;
    padding-right: 0.8rem !important;
    max-width: 600px !important;
}

html, body, [class*="css"], .stRadio label {
    font-family: 'Press Start 2P', monospace !important;
    background-color: #121212;
    color: #f0f0f0;
}

.stButton>button {
    font-family: 'Press Start 2P', monospace;
    background-color: #ff2a6d;
    color: white;
    border: 3px solid #ffffff;
    border-radius: 0px;
    padding: 10px 14px;
    width: 100%;
    font-size: 11px;
    box-shadow: 4px 4px 0px #05d9e8;
    cursor: pointer;
    margin-top: 2px;
}
.stButton>button:hover { background-color: #d11a55; color: white; }

.retro-box {
    border: 4px solid #05d9e8;
    background-color: #1e1e2e;
    padding: 14px;
    margin-bottom: 12px;
    box-shadow: 5px 5px 0px #ff2a6d;
    line-height: 1.5;
    font-size: 11px;
}

.hud-bar {
    display: flex;
    justify-content: space-between;
    align-items: center;
    background-color: #0b0b14;
    border: 3px solid #333;
    padding: 8px 10px;
    margin-bottom: 8px;
    font-size: 9px;
    color: #ffd700;
}

h1, h2, h3 {
    color: #05d9e8;
    text-align: center;
    font-size: 15px !important;
    line-height: 1.4;
    margin-top: 0px !important;
    margin-bottom: 10px !important;
    padding-top: 0px !important;
}
</style>
""", unsafe_allow_html=True)

# Control de estados
if "nivel" not in st.session_state:
    st.session_state.nivel = 0
if "musica" not in st.session_state:
    st.session_state.musica = False

# --- BARRA SUPERIOR (HUD + BOTÓN DE MÚSICA COMPACTO) ---
col_hud, col_m2 = st.columns([3.2, 1])
with col_hud:
    mundo_str = f"1-{st.session_state.nivel}" if st.session_state.nivel > 0 else "START"
    st.markdown(
        f"<div class='hud-bar'>"
        f"<span>1UP:{NOMBRE_JUGADOR_2.upper()}</span>"
        f"<span>MUNDO:{mundo_str}</span>"
        f"<span>❤️❤️❤️</span>"
        f"</div>",
        unsafe_allow_html=True
    )
with col_m2:
    label_musica = "🔊 ON" if st.session_state.musica else "🔇 OFF"
    if st.button(label_musica, key="btn_musica"):
        st.session_state.musica = not st.session_state.musica
        st.rerun()

if st.session_state.musica:
    components.html("""
    <script>
    const AudioCtx = window.AudioContext || window.webkitAudioContext;
    const ctx = new AudioCtx();
    const melodia = [
        [659.25, 0.15], [659.25, 0.15], [0, 0.15], [659.25, 0.15],
        [0, 0.15], [523.25, 0.15], [659.25, 0.3], [783.99, 0.3],
        [0, 0.3], [392.00, 0.3], [0, 0.3],
        [523.25, 0.25], [0, 0.1], [392.00, 0.25], [0, 0.1], [329.63, 0.25],
        [0, 0.1], [440.00, 0.2], [493.88, 0.2], [466.16, 0.15], [440.00, 0.25],
        [392.00, 0.2], [659.25, 0.2], [783.99, 0.2], [880.00, 0.25],
        [698.46, 0.15], [783.99, 0.2], [0, 0.1], [659.25, 0.2],
        [523.25, 0.15], [587.33, 0.15], [493.88, 0.3], [0, 0.4]
    ];
    let idx = 0;
    function tocarNota() {
        if (ctx.state === 'suspended') ctx.resume();
        const [freq, dur] = melodia[idx];
        if (freq > 0) {
            const osc = ctx.createOscillator();
            const gain = ctx.createGain();
            osc.type = 'square';
            osc.frequency.value = freq;
            gain.gain.setValueAtTime(0.04, ctx.currentTime);
            gain.gain.exponentialRampToValueAtTime(0.001, ctx.currentTime + dur);
            osc.connect(gain);
            gain.connect(ctx.destination);
            osc.start();
            osc.stop(ctx.currentTime + dur);
        }
        idx = (idx + 1) % melodia.length;
        setTimeout(tocarNota, dur * 1000);
    }
    tocarNota();
    </script>
    """, height=0)

# ==========================================
# PANTALLA 0: INICIO
# ==========================================
if st.session_state.nivel == 0:
    st.markdown("<h1>👾 NUESTRA HISTORIA 👾</h1>", unsafe_allow_html=True)
    st.markdown(f"""
    <div class='retro-box' style='text-align:center; padding: 24px 16px;'>
        <p style='font-size:11px;'>AVENTURA DE:</p>
        <p style='color:#ff2a6d; font-size:15px; margin: 14px 0;'>{NOMBRE_JUGADOR_1} ❤️ {NOMBRE_JUGADOR_2}</p>
        <p style='font-size:9px; color:#05d9e8;'>TIP: ACTIVA EL SONIDO ARRIBA 🔊</p>
        <p style='font-size:9px; color:#aaa; margin-top:14px; margin-bottom:0;'>INSERT COIN TO START</p>
    </div>
    """, unsafe_allow_html=True)
    if st.button("▶ PRESIONA START"):
        st.session_state.nivel = 1
        st.rerun()

# ==========================================
# NIVEL 1: QUIZ DE PAREJA
# ==========================================
elif st.session_state.nivel == 1:
    st.markdown("<h2>NIVEL 1: ¿CUÁNTO ME CONOCES?</h2>", unsafe_allow_html=True)
    st.markdown(f"<div class='retro-box'>{PREGUNTA_QUIZ}</div>", unsafe_allow_html=True)
    eleccion = st.radio("Elige tu respuesta:", OPCIONES_QUIZ)
    
    if st.button("CONFIRMAR RESPUESTA"):
        if eleccion == RESPUESTA_CORRECTA:
            st.success("¡CORRECTO! +1000 PTS")
            st.session_state.nivel = 2
            st.rerun()
        else:
            st.error("¡ERROR! Castigo: Me debes unos tacos. Intenta de nuevo.")

# ==========================================
# NIVEL 2: RECUERDO DESBLOQUEADO
# ==========================================
elif st.session_state.nivel == 2:
    st.markdown("<h2>NIVEL 2: RECUERDO DESBLOQUEADO</h2>", unsafe_allow_html=True)
    # Imagen con altura controlada para evitar scroll
    st.markdown(
        f"<div style='text-align:center; margin-bottom:10px;'>"
        f"<img src='{URL_FOTO}' style='max-height:240px; width:auto; max-width:100%; border:4px solid #fff; box-shadow: 4px 4px 0px #05d9e8;'>"
        f"</div>",
        unsafe_allow_html=True
    )
    st.markdown(f"<div class='retro-box'>{RECUERDO_TEXTO}</div>", unsafe_allow_html=True)
    if st.button("IR AL MUNDO ARCADE 🧡 ▶"):
        st.session_state.nivel = 3
        st.rerun()

# ==========================================
# NIVEL 3: MUNDO ARCADE CON GORRITO NARANJA, TORSO BLANCO, PANTALÓN AZUL Y TIROLESA
# ==========================================
elif st.session_state.nivel == 3:
    st.markdown("<h2>🧡 MUNDO 1-1: LA TIROLESA DEL AMOR 🧡</h2>", unsafe_allow_html=True)
    st.markdown(
        "<p style='text-align:center; font-size:9px; color:#aaa; line-height:1.4; margin-bottom:6px;'>"
        "1. Junta los 3 corazones y golpea el bloque [?]<br>"
        "2. Sube a la plataforma alta y salta a la TIROLESA"
        "</p>",
        unsafe_allow_html=True
    )

    arcade_html = """
    <div style="text-align:center; font-family:'Press Start 2P', monospace; user-select:none;">
        <canvas id="gameCanvas" width="540" height="235" style="border:4px solid #05d9e8; background:#5c94fc; max-width:100%; box-shadow: 5px 5px 0px #ff2a6d;"></canvas>
        
        <div style="margin-top:8px; display:flex; justify-content:space-between; max-width:540px; margin-left:auto; margin-right:auto;">
            <div>
                <button ontouchstart="keys.left=true" ontouchend="keys.left=false" onmousedown="keys.left=true" onmouseup="keys.left=false"
                    style="font-family:'Press Start 2P'; background:#1e1e2e; color:#fff; border:3px solid #fff; padding:11px 16px; font-size:13px; cursor:pointer;">◀</button>
                <button ontouchstart="keys.right=true" ontouchend="keys.right=false" onmousedown="keys.right=true" onmouseup="keys.right=false"
                    style="font-family:'Press Start 2P'; background:#1e1e2e; color:#fff; border:3px solid #fff; padding:11px 16px; font-size:13px; margin-left:6px; cursor:pointer;">▶</button>
            </div>
            <button ontouchstart="saltar()" onmousedown="saltar()"
                style="font-family:'Press Start 2P'; background:#ff7700; color:#fff; border:3px solid #fff; padding:11px 16px; font-size:11px; cursor:pointer;">SALTAR ⬆</button>
        </div>
        <p id="statusText" style="color:#ffd700; font-size:9px; margin-top:8px; margin-bottom:0; line-height:1.4;">CORAZONES: 0/3 | BLOQUE [?]: PENDIENTE</p>
    </div>

    <script>
    const canvas = document.getElementById("gameCanvas");
    const ctx = canvas.getContext("2d");
    const AudioCtx = window.AudioContext || window.webkitAudioContext;
    const sfxCtx = new AudioCtx();

    function playSFX(type) {
        if (sfxCtx.state === 'suspended') sfxCtx.resume();
        const osc = sfxCtx.createOscillator();
        const gain = sfxCtx.createGain();
        osc.connect(gain);
        gain.connect(sfxCtx.destination);
        const now = sfxCtx.currentTime;

        if (type === 'jump') {
            osc.type = 'square';
            osc.frequency.setValueAtTime(220, now);
            osc.frequency.exponentialRampToValueAtTime(580, now + 0.15);
            gain.gain.setValueAtTime(0.08, now);
            gain.gain.exponentialRampToValueAtTime(0.001, now + 0.15);
            osc.start(now); osc.stop(now + 0.15);
        } else if (type === 'coin') {
            osc.type = 'sine';
            osc.frequency.setValueAtTime(987.77, now);
            osc.frequency.setValueAtTime(1318.51, now + 0.08);
            gain.gain.setValueAtTime(0.1, now);
            gain.gain.exponentialRampToValueAtTime(0.001, now + 0.25);
            osc.start(now); osc.stop(now + 0.25);
        } else if (type === 'zipline') {
            osc.type = 'sawtooth';
            osc.frequency.setValueAtTime(650, now);
            osc.frequency.exponentialRampToValueAtTime(320, now + 0.9);
            gain.gain.setValueAtTime(0.06, now);
            gain.gain.exponentialRampToValueAtTime(0.001, now + 0.9);
            osc.start(now); osc.stop(now + 0.9);
        } else if (type === 'win') {
            const notes = [523.25, 659.25, 783.99, 1046.50];
            notes.forEach((n, i) => {
                const o = sfxCtx.createOscillator();
                const g = sfxCtx.createGain();
                o.type = 'square';
                o.frequency.value = n;
                g.gain.setValueAtTime(0.08, now + i*0.1);
                g.gain.exponentialRampToValueAtTime(0.001, now + i*0.1 + 0.2);
                o.connect(g); g.connect(sfxCtx.destination);
                o.start(now + i*0.1); o.stop(now + i*0.1 + 0.2);
            });
        }
    }

    const keys = { left: false, right: false };
    document.addEventListener("keydown", e => {
        if (e.code === "ArrowLeft" || e.code === "KeyA") keys.left = true;
        if (e.code === "ArrowRight" || e.code === "KeyD") keys.right = true;
        if (e.code === "Space" || e.code === "ArrowUp" || e.code === "KeyW") saltar();
    });
    document.addEventListener("keyup", e => {
        if (e.code === "ArrowLeft" || e.code === "KeyA") keys.left = false;
        if (e.code === "ArrowRight" || e.code === "KeyD") keys.right = false;
    });

    const groundY = 200;
    let player = { x: 25, y: 162, w: 26, h: 34, vx: 0, vy: 0, grounded: false, onZipline: false };
    
    let platforms = [
        { x: 95, y: 150, w: 75, h: 12 },
        { x: 200, y: 108, w: 75, h: 12 },
        { x: 140, y: 168, w: 50, h: 11 }
    ];
    let qBlock = { x: 118, y: 95, w: 25, h: 25, hit: false };
    let hearts = [
        { x: 122, y: 65, collected: false },
        { x: 228, y: 80, collected: false },
        { x: 330, y: 168, collected: false }
    ];
    let pipe = { x: 285, y: 168, w: 28, h: 32 };

    const zip = { x1: 265, y1: 58, x2: 485, y2: 105, t: 0 };
    let sparks = [];
    let flag = { x: 495, y: 90, w: 10, h: 110 };
    let levelClear = false;

    function saltar() {
        if (player.grounded && !levelClear && !player.onZipline) {
            player.vy = -9.8;
            player.grounded = false;
            playSFX('jump');
        }
    }

    function update() {
        if (levelClear) return;

        const readyForZip = hearts.every(h => h.collected) && qBlock.hit;

        if (player.onZipline) {
            zip.t += 0.018;
            const zx = zip.x1 + (zip.x2 - zip.x1) * zip.t;
            const zy = zip.y1 + (zip.y2 - zip.y1) * zip.t;
            player.x = zx - player.w / 2;
            player.y = zy + 6;

            sparks.push({
                x: zx, y: zy,
                vx: (Math.random() - 0.8) * 3,
                vy: (Math.random() - 0.5) * 3,
                life: 15
            });

            if (zip.t >= 1) {
                player.onZipline = false;
                levelClear = true;
                playSFX('win');
                document.getElementById("statusText").innerText = "🎉 ¡LLEGASTE EN TIROLESA! AVANZA ABAJO 🎉";
            }
            return;
        }

        if (keys.left) player.vx = -3.5;
        else if (keys.right) player.vx = 3.5;
        else player.vx = 0;

        player.vy += 0.52;
        player.x += player.vx;
        player.y += player.vy;

        if (player.x < 0) player.x = 0;
        if (player.x + player.w > 460) player.x = 460 - player.w;

        player.grounded = false;

        if (player.x + player.w < 385 && player.y + player.h >= groundY) {
            player.y = groundY - player.h;
            player.vy = 0;
            player.grounded = true;
        }
        if (player.y > canvas.height) {
            player.x = 25; player.y = 155; player.vy = 0;
        }

        platforms.forEach(p => {
            if (player.vy >= 0 &&
                player.x + player.w > p.x && player.x < p.x + p.w &&
                player.y + player.h >= p.y && player.y + player.h <= p.y + p.h + 8) {
                player.y = p.y - player.h;
                player.vy = 0;
                player.grounded = true;
            }
        });

        if (player.x + player.w > pipe.x && player.x < pipe.x + pipe.w &&
            player.y + player.h > pipe.y) {
            if (player.vy >= 0 && player.y + player.h - player.vy <= pipe.y + 5) {
                player.y = pipe.y - player.h;
                player.vy = 0;
                player.grounded = true;
            } else if (player.vx > 0) {
                player.x = pipe.x - player.w;
            } else if (player.vx < 0) {
                player.x = pipe.x + pipe.w;
            }
        }

        if (player.vy < 0 &&
            player.x + player.w > qBlock.x && player.x < qBlock.x + qBlock.w &&
            player.y <= qBlock.y + qBlock.h && player.y >= qBlock.y + 8) {
            player.vy = 2;
            if (!qBlock.hit) {
                qBlock.hit = true;
                playSFX('coin');
            }
        }

        hearts.forEach(h => {
            if (!h.collected &&
                player.x < h.x + 20 && player.x + player.w > h.x &&
                player.y < h.y + 20 && player.y + player.h > h.y) {
                h.collected = true;
                playSFX('coin');
            }
        });

        if (readyForZip &&
            Math.abs((player.x + player.w/2) - zip.x1) < 25 &&
            Math.abs(player.y - zip.y1) < 28) {
            player.onZipline = true;
            playSFX('zipline');
        }

        const count = hearts.filter(h => h.collected).length;
        if (readyForZip) {
            document.getElementById("statusText").innerText = "✨ ¡TIROLESA ACTIVA! SUBE Y SALTA AL CABLE ✨";
        } else {
            document.getElementById("statusText").innerText =
                `CORAZONES: ${count}/3 | BLOQUE [?]: ${qBlock.hit ? '¡LISTO!' : 'GOLPÉALO'}`;
        }
    }

    function draw() {
        ctx.clearRect(0, 0, canvas.width, canvas.height);
        const readyForZip = hearts.every(h => h.collected) && qBlock.hit;

        // Nubes
        ctx.fillStyle = "rgba(255,255,255,0.85)";
        ctx.fillRect(50, 28, 50, 14); ctx.fillRect(62, 20, 26, 10);
        ctx.fillRect(360, 32, 60, 14); ctx.fillRect(375, 22, 30, 12);

        // Suelo
        ctx.fillStyle = "#c84c0c";
        ctx.fillRect(0, groundY, 385, 35);
        ctx.fillRect(465, groundY, 75, 35);
        ctx.fillStyle = "#00a800";
        ctx.fillRect(0, groundY, 385, 7);
        ctx.fillRect(465, groundY, 75, 7);

        // Plataformas
        ctx.fillStyle = "#e09050";
        platforms.forEach(p => {
            ctx.fillRect(p.x, p.y, p.w, p.h);
            ctx.strokeStyle = "#000";
            ctx.strokeRect(p.x, p.y, p.w, p.h);
        });

        // Tubería
        ctx.fillStyle = "#00a800";
        ctx.fillRect(pipe.x, pipe.y, pipe.w, pipe.h);
        ctx.fillRect(pipe.x - 3, pipe.y, pipe.w + 6, 9);
        ctx.strokeStyle = "#000";
        ctx.strokeRect(pipe.x, pipe.y, pipe.w, pipe.h);

        // Bloque [?]
        ctx.fillStyle = qBlock.hit ? "#888" : "#ffd700";
        ctx.fillRect(qBlock.x, qBlock.y, qBlock.w, qBlock.h);
        ctx.strokeStyle = "#000";
        ctx.strokeRect(qBlock.x, qBlock.y, qBlock.w, qBlock.h);
        ctx.fillStyle = "#000";
        ctx.font = "12px 'Press Start 2P'";
        ctx.fillText(qBlock.hit ? "♥" : "?", qBlock.x + 6, qBlock.y + 18);

        // Corazones
        hearts.forEach(h => {
            if (!h.collected) {
                ctx.font = "17px Arial";
                ctx.fillText("❤️", h.x, h.y + 15);
            }
        });

        // Tirolesa
        ctx.fillStyle = "#555";
        ctx.fillRect(zip.x1 - 3, zip.y1, 6, 50);
        ctx.strokeStyle = readyForZip ? "#ffd700" : "#888";
        ctx.lineWidth = readyForZip ? 3 : 2;
        ctx.beginPath();
        ctx.moveTo(zip.x1, zip.y1);
        ctx.lineTo(zip.x2, zip.y2);
        ctx.stroke();
        ctx.lineWidth = 1;

        const poleaX = zip.x1 + (zip.x2 - zip.x1) * zip.t;
        const poleaY = zip.y1 + (zip.y2 - zip.y1) * zip.t;
        ctx.fillStyle = readyForZip ? "#ff7700" : "#aaa";
        ctx.fillRect(poleaX - 6, poleaY - 5, 12, 10);

        sparks.forEach((s, idx) => {
            s.x += s.vx; s.y += s.vy; s.life--;
            ctx.fillStyle = "#ffd700";
            ctx.fillRect(s.x, s.y, 3, 3);
            if (s.life <= 0) sparks.splice(idx, 1);
        });

        // Bandera
        ctx.fillStyle = "#fff";
        ctx.fillRect(flag.x, flag.y, 4, flag.h);
        ctx.fillStyle = readyForZip ? "#00e676" : "#ff2a6d";
        ctx.beginPath();
        ctx.moveTo(flag.x + 4, flag.y);
        ctx.lineTo(flag.x + 32, flag.y + 14);
        ctx.lineTo(flag.x + 4, flag.y + 28);
        ctx.fill();

        // --- PERSONAJE: GORRITO NARANJA, TORSO BLANCO, PANTALÓN AZUL ---
        // Gorrito naranja + visera
        ctx.fillStyle = "#ff7700";
        ctx.fillRect(player.x + 2, player.y, 22, 7);
        ctx.fillRect(player.x + 15, player.y + 4, 12, 3);
        // Cara
        ctx.fillStyle = "#ffcc99";
        ctx.fillRect(player.x + 4, player.y + 7, 18, 9);
        // Torso blanco
        ctx.fillStyle = "#ffffff";
        ctx.fillRect(player.x + 3, player.y + 16, 20, 9);
        // Pantalón azul
        ctx.fillStyle = "#0055ff";
        ctx.fillRect(player.x + 4, player.y + 25, 18, 9);

        if (levelClear) {
            ctx.fillStyle = "rgba(0,0,0,0.75)";
            ctx.fillRect(65, 65, 410, 85);
            ctx.strokeStyle = "#00e676";
            ctx.lineWidth = 4;
            ctx.strokeRect(65, 65, 410, 85);
            ctx.fillStyle = "#00e676";
            ctx.font = "14px 'Press Start 2P'";
            ctx.fillText("¡MUNDO SUPERADO!", 145, 102);
            ctx.fillStyle = "#fff";
            ctx.font = "9px 'Press Start 2P'";
            ctx.fillText("CONTINÚA AL SIGUIENTE RETO ↓", 135, 128);
        }
    }

    function loop() {
        update();
        draw();
        requestAnimationFrame(loop);
    }
    loop();
    </script>
    """
    components.html(arcade_html, height=320)

    if st.button("SIGUIENTE NIVEL: LLUVIA DE AMOR 💖 ▶"):
        st.session_state.nivel = 4
        st.rerun()

# ==========================================
# NIVEL 4: MINIJUEGO ARCADE "LLUVIA DE AMOR" (PERSONAJE GRANDE)
# ==========================================
elif st.session_state.nivel == 4:
    st.markdown("<h2>💖 NIVEL 4: LLUVIA DE AMOR 💖</h2>", unsafe_allow_html=True)
    st.markdown(
        "<p style='text-align:center; font-size:9px; color:#aaa; line-height:1.4; margin-bottom:6px;'>"
        "Atrapa ❤️ (+15 pts) y 🌮 (+25 pts) hasta llegar a 100 PTS.<br>"
        "¡Esquiva las nubes de estrés ⛈️!"
        "</p>",
        unsafe_allow_html=True
    )

    catch_html = """
    <div style="text-align:center; font-family:'Press Start 2P', monospace; user-select:none;">
        <canvas id="catchCanvas" width="540" height="235" style="border:4px solid #ff2a6d; background:#1e1e2e; max-width:100%; box-shadow: 5px 5px 0px #05d9e8;"></canvas>
        
        <div style="margin-top:8px; display:flex; justify-content:center; gap:25px;">
            <button ontouchstart="cKeys.left=true" ontouchend="cKeys.left=false" onmousedown="cKeys.left=true" onmouseup="cKeys.left=false"
                style="font-family:'Press Start 2P'; background:#05d9e8; color:#000; border:3px solid #fff; padding:12px 24px; font-size:14px; cursor:pointer;">◀ IZQ</button>
            <button ontouchstart="cKeys.right=true" ontouchend="cKeys.right=false" onmousedown="cKeys.right=true" onmouseup="cKeys.right=false"
                style="font-family:'Press Start 2P'; background:#05d9e8; color:#000; border:3px solid #fff; padding:12px 24px; font-size:14px; cursor:pointer;">DER ▶</button>
        </div>
        <p id="catchScore" style="color:#00e676; font-size:11px; margin-top:8px; margin-bottom:0;">PUNTOS DE AMOR: 0 / 100</p>
    </div>

    <script>
    const cCanvas = document.getElementById("catchCanvas");
    const cCtx = cCanvas.getContext("2d");
    const AudioCtx = window.AudioContext || window.webkitAudioContext;
    const cSfx = new AudioCtx();

    function playCatchSFX(good) {
        if (cSfx.state === 'suspended') cSfx.resume();
        const osc = cSfx.createOscillator();
        const gain = cSfx.createGain();
        osc.connect(gain); gain.connect(cSfx.destination);
        const now = cSfx.currentTime;
        if (good) {
            osc.type = 'triangle';
            osc.frequency.setValueAtTime(587.33, now);
            osc.frequency.setValueAtTime(880.00, now + 0.08);
            gain.gain.setValueAtTime(0.1, now);
            gain.gain.exponentialRampToValueAtTime(0.001, now + 0.22);
        } else {
            osc.type = 'sawtooth';
            osc.frequency.setValueAtTime(160, now);
            osc.frequency.exponentialRampToValueAtTime(70, now + 0.25);
            gain.gain.setValueAtTime(0.1, now);
            gain.gain.exponentialRampToValueAtTime(0.001, now + 0.25);
        }
        osc.start(now); osc.stop(now + 0.25);
    }

    const cKeys = { left: false, right: false };
    document.addEventListener("keydown", e => {
        if (e.code === "ArrowLeft" || e.code === "KeyA") cKeys.left = true;
        if (e.code === "ArrowRight" || e.code === "KeyD") cKeys.right = true;
    });
    document.addEventListener("keyup", e => {
        if (e.code === "ArrowLeft" || e.code === "KeyA") cKeys.left = false;
        if (e.code === "ArrowRight" || e.code === "KeyD") cKeys.right = false;
    });

    // Personaje mucho más grande y visible
    let hero = { x: 236, y: 170, w: 68, h: 58 };
    let items = [];
    let score = 0;
    let frame = 0;
    let won = false;

    function spawnItem() {
        const r = Math.random();
        let tipo = { emoji: "❤️", pts: 15, good: true, speed: 2.5 };
        if (r > 0.72) tipo = { emoji: "🌮", pts: 25, good: true, speed: 3.1 };
        else if (r > 0.48) tipo = { emoji: "⛈️", pts: -20, good: false, speed: 2.8 };

        items.push({
            x: Math.random() * (cCanvas.width - 45) + 10,
            y: -20,
            ...tipo
        });
    }

    function updateCatch() {
        if (won) return;
        frame++;
        if (frame % 42 === 0) spawnItem();

        if (cKeys.left) hero.x -= 5.8;
        if (cKeys.right) hero.x += 5.8;
        if (hero.x < 0) hero.x = 0;
        if (hero.x + hero.w > cCanvas.width) hero.x = cCanvas.width - hero.w;

        items.forEach((it, idx) => {
            it.y += it.speed;
            if (it.y + 22 >= hero.y && it.y <= hero.y + hero.h &&
                it.x + 22 >= hero.x && it.x <= hero.x + hero.w) {
                score = Math.max(0, score + it.pts);
                playCatchSFX(it.good);
                items.splice(idx, 1);
                document.getElementById("catchScore").innerText = `PUNTOS DE AMOR: ${score} / 100`;
                if (score >= 100) {
                    won = true;
                    document.getElementById("catchScore").innerText = "🏆 ¡100 PUNTOS! ABRE TU CARTA ABAJO 🏆";
                }
            } else if (it.y > cCanvas.height) {
                items.splice(idx, 1);
            }
        });
    }

    function drawCatch() {
        cCtx.clearRect(0, 0, cCanvas.width, cCanvas.height);

        // Estrellitas de fondo
        cCtx.fillStyle = "rgba(255,255,255,0.25)";
        for (let i = 0; i < 15; i++) {
            cCtx.fillRect((i * 73) % 540, (i * 41 + frame) % 235, 2, 2);
        }

        // --- PERSONAJE GRANDE: GORRITO NARANJA, TORSO BLANCO, PANTALÓN AZUL ---
        // Gorrito naranja + visera
        cCtx.fillStyle = "#ff7700";
        cCtx.fillRect(hero.x + 14, hero.y, 40, 11);
        cCtx.fillRect(hero.x + 42, hero.y + 6, 16, 5);
        // Cara + ojos pixel
        cCtx.fillStyle = "#ffcc99";
        cCtx.fillRect(hero.x + 17, hero.y + 11, 34, 15);
        cCtx.fillStyle = "#000";
        cCtx.fillRect(hero.x + 38, hero.y + 15, 4, 5);
        // Torso blanco (playera + brazos abiertos para atrapar)
        cCtx.fillStyle = "#ffffff";
        cCtx.fillRect(hero.x + 4, hero.y + 26, 60, 16);
        cCtx.strokeStyle = "#ccc";
        cCtx.strokeRect(hero.x + 4, hero.y + 26, 60, 16);
        // Pantalón azul + zapatos
        cCtx.fillStyle = "#0055ff";
        cCtx.fillRect(hero.x + 16, hero.y + 42, 36, 14);
        cCtx.fillStyle = "#8b4513";
        cCtx.fillRect(hero.x + 12, hero.y + 54, 16, 4);
        cCtx.fillRect(hero.x + 40, hero.y + 54, 16, 4);

        // Objetos cayendo
        cCtx.font = "24px Arial";
        items.forEach(it => {
            cCtx.fillText(it.emoji, it.x, it.y + 22);
        });

        if (won) {
            cCtx.fillStyle = "rgba(0,0,0,0.78)";
            cCtx.fillRect(65, 65, 410, 88);
            cCtx.strokeStyle = "#ffd700";
            cCtx.lineWidth = 4;
            cCtx.strokeRect(65, 65, 410, 88);
            cCtx.fillStyle = "#ffd700";
            cCtx.font = "14px 'Press Start 2P'";
            cCtx.fillText("¡CORAZÓN LLENO!", 155, 104);
            cCtx.fillStyle = "#05d9e8";
            cCtx.font = "9px 'Press Start 2P'";
            cCtx.fillText("PRESIONA 'ABRIR CARTA FINAL' ↓", 125, 130);
        }
    }

    function loopCatch() {
        updateCatch();
        drawCatch();
        requestAnimationFrame(loopCatch);
    }
    loopCatch();
    </script>
    """
    components.html(catch_html, height=320)

    if st.button("ABRIR CARTA FINAL 💌"):
        st.session_state.nivel = 5
        st.rerun()

# ==========================================
# NIVEL 5: CARTA, FUEGOS ARTIFICIALES Y FANFARRIA FINAL
# ==========================================
elif st.session_state.nivel == 5:
    st.markdown("<h2>🏆 MISIÓN COMPLETADA 🏆</h2>", unsafe_allow_html=True)
    st.markdown(f"<div class='retro-box' style='margin-bottom:10px;'>{CARTA_FINAL}</div>", unsafe_allow_html=True)
    
    html_pregunta = f"""
    <div id="boxFinal" style="text-align:center; font-family:'Press Start 2P', monospace; color:white; background:#1e1e2e; padding:18px 14px; border:4px solid #ff2a6d; height:290px; position:relative; overflow:hidden;">
        <canvas id="fireworksCanvas" width="560" height="330" style="position:absolute; top:0; left:0; width:100%; height:100%; pointer-events:none; z-index:1;"></canvas>
        
        <div style="position:relative; z-index:2;">
            <p style="font-size:15px; line-height:1.5; color:#05d9e8; margin: 4px 0 10px 0; text-shadow: 2px 2px #000;">{PREGUNTA_PRINCIPAL}</p>
            <p style="font-size:10px; line-height:1.5; color:#ffffff; margin: 0 0 18px 0;">{PREGUNTA_DETALLE}</p>
            
            <button onclick="aceptar()" style="font-family:'Press Start 2P', monospace; background:#00e676; color:#000; border:3px solid #fff; padding:13px 20px; font-size:12px; cursor:pointer; margin-right:125px; box-shadow: 4px 4px 0px #000;">¡SÍ!</button>
            <button id="btnNo" onmouseover="mover()" ontouchstart="mover()" style="font-family:'Press Start 2P', monospace; background:#ff2a6d; color:#fff; border:3px solid #fff; padding:13px 20px; font-size:12px; position:absolute; left:58%; top:135px; transition:0.1s; cursor:pointer;">NO</button>
            
            <p id="msg" style="color:#ffd700; font-size:12px; margin-top:26px; line-height:1.6; text-shadow: 2px 2px #ff2a6d;"></p>
        </div>
    </div>

    <script>
        function mover() {{
            const btn = document.getElementById('btnNo');
            btn.style.left = Math.floor(Math.random() * 65 + 5) + '%';
            btn.style.top = Math.floor(Math.random() * 170 + 85) + 'px';
        }}

        function tocarFanfarria() {{
            const AudioCtx = window.AudioContext || window.webkitAudioContext;
            const ctx = new AudioCtx();
            const now = ctx.currentTime;
            const notas = [
                [392.00, 0.00, 0.12],
                [523.25, 0.13, 0.12],
                [659.25, 0.26, 0.12],
                [783.99, 0.39, 0.25],
                [659.25, 0.68, 0.15],
                [783.99, 0.86, 0.65],
                [1046.50, 1.55, 0.80]
            ];
            notas.forEach(([freq, start, dur]) => {{
                const osc = ctx.createOscillator();
                const gain = ctx.createGain();
                osc.type = 'square';
                osc.frequency.value = freq;
                gain.gain.setValueAtTime(0.09, now + start);
                gain.gain.exponentialRampToValueAtTime(0.001, now + start + dur);
                osc.connect(gain);
                gain.connect(ctx.destination);
                osc.start(now + start);
                osc.stop(now + start + dur);
            }});
        }}

        const fwCanvas = document.getElementById('fireworksCanvas');
        const fctx = fwCanvas.getContext('2d');
        let particulas = [];
        let celebrando = false;

        function crearExplosion(x, y) {{
            const colores = ['#ff2a6d', '#05d9e8', '#00e676', '#ffd700', '#ffffff', '#ff7700'];
            for (let i = 0; i < 45; i++) {{
                const angulo = Math.random() * Math.PI * 2;
                const velocidad = Math.random() * 4.5 + 1.5;
                particulas.push({{
                    x: x,
                    y: y,
                    vx: Math.cos(angulo) * velocidad,
                    vy: Math.sin(angulo) * velocidad,
                    alpha: 1,
                    color: colores[Math.floor(Math.random() * colores.length)],
                    size: Math.random() * 4 + 2
                }});
            }}
        }}

        function animarFuegos() {{
            if (!celebrando) return;
            fctx.clearRect(0, 0, fwCanvas.width, fwCanvas.height);
            particulas.forEach((p, index) => {{
                p.x += p.vx;
                p.y += p.vy;
                p.vy += 0.06;
                p.alpha -= 0.015;
                if (p.alpha <= 0) {{
                    particulas.splice(index, 1);
                }} else {{
                    fctx.globalAlpha = p.alpha;
                    fctx.fillStyle = p.color;
                    fctx.fillRect(p.x, p.y, p.size, p.size);
                }}
            }});
            fctx.globalAlpha = 1;
            requestAnimationFrame(animarFuegos);
        }}

        function aceptar() {{
            document.getElementById('btnNo').style.display = 'none';
            document.getElementById('msg').innerHTML = '🎆🌲 ¡NOS VAMOS A HONEY! 🌲🎆<br><span style="font-size:10px; color:#05d9e8;">AVENTURA DESBLOQUEADA</span>';
            tocarFanfarria();
            if (!celebrando) {{
                celebrando = true;
                animarFuegos();
                crearExplosion(150, 110);
                crearExplosion(410, 95);
                setInterval(() => {{
                    crearExplosion(Math.random() * 440 + 60, Math.random() * 160 + 35);
                }}, 650);
            }}
        }}
    </script>
    """
    components.html(html_pregunta, height=340)