import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(page_title="Jugador 2 - Nuestra Historia", page_icon="👾", layout="centered")

# --- PERSONALIZA AQUÍ TUS DATOS ---
NOMBRE_JUGADOR_1 = "Joel"
NOMBRE_JUGADOR_2 = "Mónica"
PREGUNTA_QUIZ = "¿En qué mes fue nuestra primera salida?"
OPCIONES_QUIZ = ["Febrero", "Noviembre", "Octubre", "Diciembre"]
RESPUESTA_CORRECTA = "Noviembre"
RECUERDO_TEXTO = "Ese día supe que quería pasar todos mis niveles contigo."
URL_FOTO = "https://images.unsplash.com/photo-1518199266791-5375a83190b7?w=600"
CARTA_FINAL = (
    "Gracias por ser mi mejor equipo en esta aventura. "
    "No importa qué tan difícil se ponga el juego, siempre te elijo como mi persona favorita."
)
PREGUNTA_SORPRESA = "¿Quieres seguir jugando esta vida conmigo?"
# ----------------------------------

# Estilo Retro Pixel Art
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Press+Start+2P&display=swap');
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
    padding: 12px 20px;
    width: 100%;
    box-shadow: 4px 4px 0px #05d9e8;
    cursor: pointer;
}
.stButton>button:hover { background-color: #d11a55; color: white; }
.retro-box {
    border: 4px solid #05d9e8;
    background-color: #1e1e2e;
    padding: 20px;
    margin-bottom: 20px;
    box-shadow: 6px 6px 0px #ff2a6d;
    line-height: 1.6;
    font-size: 13px;
}
h1, h2, h3 { color: #05d9e8; text-align: center; font-size: 18px !important; line-height: 1.5; }
</style>
""", unsafe_allow_html=True)

# Control de estados
if "nivel" not in st.session_state:
    st.session_state.nivel = 0
if "hp_rutina" not in st.session_state:
    st.session_state.hp_rutina = 100
if "musica" not in st.session_state:
    st.session_state.musica = False

# --- REPRODUCTOR DE MÚSICA CHIPTUNE 8-BIT GLOBAL ---
col_m1, col_m2 = st.columns([3, 1])
with col_m2:
    label_musica = "🔊 ON" if st.session_state.musica else "🔇 OFF"
    if st.button(label_musica, key="btn_musica"):
        st.session_state.musica = not st.session_state.musica
        st.rerun()

if st.session_state.musica:
    # Melodía arcade alegre en bucle usando Web Audio API
    components.html("""
    <script>
    const AudioCtx = window.AudioContext || window.webkitAudioContext;
    const ctx = new AudioCtx();
    // Notas estilo videojuego retro (frecuencia en Hz, duración en seg)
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
    st.markdown("<h1>👾 JUGADOR 2 👾</h1>", unsafe_allow_html=True)
    st.markdown(f"""
    <div class='retro-box' style='text-align:center;'>
        <p>HISTORIA DE:</p>
        <p style='color:#ff2a6d; font-size:16px;'>{NOMBRE_JUGADOR_1} ❤️ {NOMBRE_JUGADOR_2}</p>
        <p style='font-size:10px; color:#05d9e8;'>TIP: ACTIVA EL SONIDO ARRIBA 🔊</p>
        <p style='font-size:10px; color:#aaa; margin-top:15px;'>INSERT COIN TO START</p>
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
    st.image(URL_FOTO, use_container_width=True)
    st.markdown(f"<div class='retro-box'>{RECUERDO_TEXTO}</div>", unsafe_allow_html=True)
    if st.button("IR AL MUNDO ARCADE 🍄 ▶"):
        st.session_state.nivel = 3
        st.rerun()

# ==========================================
# NIVEL 3: MINI-JUEGO ARCADE TIPO MARIO BROS
# ==========================================
elif st.session_state.nivel == 3:
    st.markdown("<h2>🍄 MUNDO 1-1: ATRAPA LOS CORAZONES 🍄</h2>", unsafe_allow_html=True)
    st.markdown(
        "<p style='text-align:center; font-size:10px; color:#aaa;'>"
        "Recoge los 3 corazones, golpea el bloque [?] y llega a la bandera"
        "</p>",
        unsafe_allow_html=True
    )

    arcade_html = """
    <div style="text-align:center; font-family:'Press Start 2P', monospace; user-select:none;">
        <canvas id="gameCanvas" width="540" height="270" style="border:4px solid #05d9e8; background:#5c94fc; max-width:100%; box-shadow: 6px 6px 0px #ff2a6d;"></canvas>
        
        <!-- Controles táctiles para celular -->
        <div style="margin-top:12px; display:flex; justify-content:space-between; max-width:540px; margin-left:auto; margin-right:auto;">
            <div>
                <button ontouchstart="keys.left=true" ontouchend="keys.left=false" onmousedown="keys.left=true" onmouseup="keys.left=false"
                    style="font-family:'Press Start 2P'; background:#1e1e2e; color:#fff; border:3px solid #fff; padding:14px 18px; font-size:14px; cursor:pointer;">◀</button>
                <button ontouchstart="keys.right=true" ontouchend="keys.right=false" onmousedown="keys.right=true" onmouseup="keys.right=false"
                    style="font-family:'Press Start 2P'; background:#1e1e2e; color:#fff; border:3px solid #fff; padding:14px 18px; font-size:14px; margin-left:8px; cursor:pointer;">▶</button>
            </div>
            <button ontouchstart="saltar()" onmousedown="saltar()"
                style="font-family:'Press Start 2P'; background:#ff2a6d; color:#fff; border:3px solid #fff; padding:14px 20px; font-size:12px; cursor:pointer;">SALTAR ⬆</button>
        </div>
        <p id="statusText" style="color:#ffd700; font-size:11px; margin-top:10px;">CORAZONES: 0/3 | BLOQUE [?]: PENDIENTE</p>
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

    const groundY = 230;
    let player = { x: 30, y: 190, w: 24, h: 30, vx: 0, vy: 0, grounded: false };
    let platforms = [
        { x: 110, y: 175, w: 70, h: 14 },
        { x: 290, y: 165, w: 80, h: 14 }
    ];
    let qBlock = { x: 220, y: 130, w: 28, h: 28, hit: false };
    let hearts = [
        { x: 135, y: 145, collected: false },
        { x: 320, y: 135, collected: false },
        { x: 410, y: 195, collected: false }
    ];
    let pipe = { x: 260, y: 195, w: 28, h: 35 };
    let flag = { x: 485, y: 90, w: 10, h: 140 };
    let levelClear = false;

    function saltar() {
        if (player.grounded && !levelClear) {
            player.vy = -10.5;
            player.grounded = false;
            playSFX('jump');
        }
    }

    function update() {
        if (levelClear) return;

        if (keys.left) player.vx = -3.5;
        else if (keys.right) player.vx = 3.5;
        else player.vx = 0;

        player.vy += 0.52; // gravedad
        player.x += player.vx;
        player.y += player.vy;

        // Límites laterales
        if (player.x < 0) player.x = 0;
        if (player.x + player.w > canvas.width) player.x = canvas.width - player.w;

        player.grounded = false;

        // Suelo
        if (player.y + player.h >= groundY) {
            player.y = groundY - player.h;
            player.vy = 0;
            player.grounded = true;
        }

        // Plataformas
        platforms.forEach(p => {
            if (player.vy >= 0 &&
                player.x + player.w > p.x && player.x < p.x + p.w &&
                player.y + player.h >= p.y && player.y + player.h <= p.y + p.h + 8) {
                player.y = p.y - player.h;
                player.vy = 0;
                player.grounded = true;
            }
        });

        // Tubería sólida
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

        // Golpear bloque sorpresa [?] desde abajo
        if (player.vy < 0 &&
            player.x + player.w > qBlock.x && player.x < qBlock.x + qBlock.w &&
            player.y <= qBlock.y + qBlock.h && player.y >= qBlock.y + 10) {
            player.vy = 2;
            if (!qBlock.hit) {
                qBlock.hit = true;
                playSFX('coin');
            }
        }

        // Recoger corazones
        hearts.forEach(h => {
            if (!h.collected &&
                player.x < h.x + 20 && player.x + player.w > h.x &&
                player.y < h.y + 20 && player.y + player.h > h.y) {
                h.collected = true;
                playSFX('coin');
            }
        });

        const count = hearts.filter(h => h.collected).length;
        document.getElementById("statusText").innerText =
            `CORAZONES: ${count}/3 | BLOQUE [?]: ${qBlock.hit ? '¡LISTO!' : 'GOLPÉALO'}`;

        // Bandera de meta
        if (count === 3 && qBlock.hit && player.x + player.w >= flag.x) {
            levelClear = true;
            playSFX('win');
            document.getElementById("statusText").innerText = "🎉 ¡NIVEL COMPLETADO! PRESIONA EL BOTÓN DE ABAJO 🎉";
        }
    }

    function draw() {
        ctx.clearRect(0, 0, canvas.width, canvas.height);

        // Nubes pixel
        ctx.fillStyle = "rgba(255,255,255,0.85)";
        ctx.fillRect(60, 40, 50, 16); ctx.fillRect(72, 30, 26, 12);
        ctx.fillRect(340, 50, 60, 16); ctx.fillRect(355, 38, 30, 14);

        // Suelo ladrillo
        ctx.fillStyle = "#c84c0c";
        ctx.fillRect(0, groundY, canvas.width, 40);
        ctx.fillStyle = "#00a800";
        ctx.fillRect(0, groundY, canvas.width, 8);

        // Plataformas
        ctx.fillStyle = "#e09050";
        platforms.forEach(p => {
            ctx.fillRect(p.x, p.y, p.w, p.h);
            ctx.strokeStyle = "#000";
            ctx.strokeRect(p.x, p.y, p.w, p.h);
        });

        // Tubería verde
        ctx.fillStyle = "#00a800";
        ctx.fillRect(pipe.x, pipe.y, pipe.w, pipe.h);
        ctx.fillRect(pipe.x - 3, pipe.y, pipe.w + 6, 10);
        ctx.strokeStyle = "#000";
        ctx.strokeRect(pipe.x, pipe.y, pipe.w, pipe.h);

        // Bloque [?]
        ctx.fillStyle = qBlock.hit ? "#888" : "#ffd700";
        ctx.fillRect(qBlock.x, qBlock.y, qBlock.w, qBlock.h);
        ctx.strokeStyle = "#000";
        ctx.strokeRect(qBlock.x, qBlock.y, qBlock.w, qBlock.h);
        ctx.fillStyle = "#000";
        ctx.font = "14px 'Press Start 2P'";
        ctx.fillText(qBlock.hit ? "♥" : "?", qBlock.x + 7, qBlock.y + 21);

        // Corazones
        hearts.forEach(h => {
            if (!h.collected) {
                ctx.fillStyle = "#ff2a6d";
                ctx.font = "18px Arial";
                ctx.fillText("❤️", h.x, h.y + 16);
            }
        });

        // Bandera de meta
        const ready = hearts.every(h => h.collected) && qBlock.hit;
        ctx.fillStyle = "#fff";
        ctx.fillRect(flag.x, flag.y, 4, flag.h);
        ctx.fillStyle = ready ? "#00e676" : "#ff2a6d";
        ctx.beginPath();
        ctx.moveTo(flag.x + 4, flag.y);
        ctx.lineTo(flag.x + 34, flag.y + 15);
        ctx.lineTo(flag.x + 4, flag.y + 30);
        ctx.fill();

        // Personaje estilo Mario
        ctx.fillStyle = "#ff0000"; // Gorra y camisa
        ctx.fillRect(player.x + 2, player.y, 20, 8);
        ctx.fillStyle = "#ffcc99"; // Cara
        ctx.fillRect(player.x + 4, player.y + 8, 16, 10);
        ctx.fillStyle = "#0055ff"; // Overol
        ctx.fillRect(player.x + 3, player.y + 18, 18, 12);

        if (levelClear) {
            ctx.fillStyle = "rgba(0,0,0,0.65)";
            ctx.fillRect(70, 80, 400, 90);
            ctx.strokeStyle = "#00e676";
            ctx.lineWidth = 4;
            ctx.strokeRect(70, 80, 400, 90);
            ctx.fillStyle = "#00e676";
            ctx.font = "14px 'Press Start 2P'";
            ctx.fillText("¡MUNDO SUPERADO!", 145, 120);
            ctx.fillStyle = "#fff";
            ctx.font = "10px 'Press Start 2P'";
            ctx.fillText("AVANZA AL JEFE FINAL ↓", 160, 148);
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
    components.html(arcade_html, height=375)

    if st.button("AVANZAR AL JEFE FINAL ⚔️ ▶"):
        st.session_state.nivel = 4
        st.rerun()

# ==========================================
# NIVEL 4: JEFE FINAL ("LA RUTINA")
# ==========================================
elif st.session_state.nivel == 4:
    st.markdown("<h2>⚔️ JEFE FINAL: LA RUTINA ⚔️</h2>", unsafe_allow_html=True)
    st.progress(st.session_state.hp_rutina / 100)
    st.markdown(f"<div class='retro-box' style='text-align:center;'>VIDA DE LA RUTINA: {st.session_state.hp_rutina}%</div>", unsafe_allow_html=True)
    
    col1, col2 = st.columns(2)
    with col1:
        if st.button("💋 ATAQUE DE BESOS"):
            st.session_state.hp_rutina = max(0, st.session_state.hp_rutina - 35)
            st.rerun()
    with col2:
        if st.button("🌮 CITA SORPRESA"):
            st.session_state.hp_rutina = max(0, st.session_state.hp_rutina - 50)
            st.rerun()
            
    if st.session_state.hp_rutina == 0:
        st.balloons()
        st.success("¡DERROTARON A LA RUTINA JUNTOS!")
        if st.button("ABRIR CARTA FINAL 💌"):
            st.session_state.nivel = 5
            st.rerun()

# ==========================================
# NIVEL 5: CARTA, FUEGOS ARTIFICIALES Y FANFARRIA FINAL
# ==========================================
elif st.session_state.nivel == 5:
    st.markdown("<h2>🏆 MISIÓN COMPLETADA 🏆</h2>", unsafe_allow_html=True)
    st.markdown(f"<div class='retro-box'>{CARTA_FINAL}</div>", unsafe_allow_html=True)
    
    html_pregunta = f"""
    <div id="boxFinal" style="text-align:center; font-family:'Press Start 2P', monospace; color:white; background:#1e1e2e; padding:25px; border:4px solid #ff2a6d; height:290px; position:relative; overflow:hidden;">
        <canvas id="fireworksCanvas" width="560" height="340" style="position:absolute; top:0; left:0; width:100%; height:100%; pointer-events:none; z-index:1;"></canvas>
        
        <div style="position:relative; z-index:2;">
            <p style="font-size:13px; line-height:1.6; color:#05d9e8;">{PREGUNTA_SORPRESA}</p>
            <button onclick="aceptar()" style="font-family:'Press Start 2P', monospace; background:#00e676; color:#000; border:3px solid #fff; padding:14px 22px; cursor:pointer; margin-top:20px; margin-right:115px; box-shadow: 4px 4px 0px #000;">¡SÍ!</button>
            <button id="btnNo" onmouseover="mover()" ontouchstart="mover()" style="font-family:'Press Start 2P', monospace; background:#ff2a6d; color:#fff; border:3px solid #fff; padding:14px 22px; position:absolute; left:58%; top:95px; transition:0.1s; cursor:pointer;">NO</button>
            <p id="msg" style="color:#ffd700; font-size:13px; margin-top:35px; line-height:1.6; text-shadow: 2px 2px #ff2a6d;"></p>
        </div>
    </div>

    <script>
        function mover() {{
            const btn = document.getElementById('btnNo');
            btn.style.left = Math.floor(Math.random() * 65 + 5) + '%';
            btn.style.top = Math.floor(Math.random() * 170 + 60) + 'px';
        }}

        // Fanfarria motivadora tipo videojuego ("¡Turún-turún-turúuuun!")
        function tocarFanfarria() {{
            const AudioCtx = window.AudioContext || window.webkitAudioContext;
            const ctx = new AudioCtx();
            const now = ctx.currentTime;
            // Secuencia triunfal estilo Mario / RPG
            const notas = [
                [392.00, 0.00, 0.12], // Sol
                [523.25, 0.13, 0.12], // Do
                [659.25, 0.26, 0.12], // Mi
                [783.99, 0.39, 0.25], // Sol agudo
                [659.25, 0.68, 0.15], // Mi
                [783.99, 0.86, 0.65], // Sol agudo largo (¡Turúuuun!)
                [1046.50, 1.55, 0.80] // Do final brillante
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

        // Sistema de chispitas y fuegos artificiales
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
                p.vy += 0.06; // gravedad suave de chispas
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
            document.getElementById('msg').innerHTML = '🎆❤️ ¡SABÍA QUE DIRÍAS QUE SÍ! ❤️🎆<br><span style="font-size:10px; color:#05d9e8;">NIVEL INFINITO DESBLOQUEADO</span>';
            tocarFanfarria();
            if (!celebrando) {{
                celebrando = true;
                animarFuegos();
                // Lanzar varias rondas de fuegos artificiales
                crearExplosion(150, 120);
                crearExplosion(410, 100);
                setInterval(() => {{
                    crearExplosion(Math.random() * 440 + 60, Math.random() * 180 + 40);
                }}, 650);
            }}
        }}
    </script>
    """
    components.html(html_pregunta, height=350)
