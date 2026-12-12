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
URL_FOTO = "https://images.unsplash.com/photo-1518199266791-5375a83190b7?w=600" # Cambia por el link de su foto o ruta local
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
html, body, [class*="css"] { font-family: 'Press Start 2P', monospace; background-color: #121212; color: #f0f0f0; }
.stButton>button {
    font-family: 'Press Start 2P', monospace;
    background-color: #ff2a6d;
    color: white;
    border: 3px solid #ffffff;
    border-radius: 0px;
    padding: 12px 20px;
    width: 100%;
    box-shadow: 4px 4px 0px #05d9e8;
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

# Control de niveles y vida del jefe
if "nivel" not in st.session_state:
    st.session_state.nivel = 0
if "hp_rutina" not in st.session_state:
    st.session_state.hp_rutina = 100

# PANTALLA 0: INICIO
if st.session_state.nivel == 0:
    st.markdown("<h1>👾 JUGADOR 2 👾</h1>", unsafe_allow_html=True)
    st.markdown(f"""
    <div class='retro-box' style='text-align:center;'>
        <p>HISTORIA DE:</p>
        <p style='color:#ff2a6d;'>{NOMBRE_JUGADOR_1} ❤️ {NOMBRE_JUGADOR_2}</p>
        <p style='font-size:10px; color:#aaa;'>INSERT COIN TO START</p>
    </div>
    """, unsafe_allow_html=True)
    if st.button("▶ PRESIONA START"):
        st.session_state.nivel = 1
        st.rerun()

# NIVEL 1: QUIZ DE PAREJA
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

# NIVEL 2: RECUERDO DESBLOQUEADO
elif st.session_state.nivel == 2:
    st.markdown("<h2>NIVEL 2: RECUERDO DESBLOQUEADO</h2>", unsafe_allow_html=True)
    st.image(URL_FOTO, use_container_width=True)
    st.markdown(f"<div class='retro-box'>{RECUERDO_TEXTO}</div>", unsafe_allow_html=True)
    if st.button("IR AL JEFE FINAL ▶"):
        st.session_state.nivel = 3
        st.rerun()

# NIVEL 3: JEFE FINAL ("LA RUTINA")
elif st.session_state.nivel == 3:
    st.markdown("<h2>⚔️ JEFE FINAL: LA RUTINA ⚔️</h2>", unsafe_allow_html=True)
    st.progress(st.session_state.hp_rutina / 100)
    st.markdown(f"<div class='retro-box' style='text-align:center;'>HP DE LA RUTINA: {st.session_state.hp_rutina}%</div>", unsafe_allow_html=True)
    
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
            st.session_state.nivel = 4
            st.rerun()

# NIVEL 4: CARTA Y BOTÓN "NO" QUE ESCAPA
elif st.session_state.nivel == 4:
    st.markdown("<h2>🏆 MISIÓN COMPLETADA 🏆</h2>", unsafe_allow_html=True)
    st.markdown(f"<div class='retro-box'>{CARTA_FINAL}</div>", unsafe_allow_html=True)
    
    # Componente HTML/JS para el botón "No" que huye al tocarlo o pasar el cursor
    html_pregunta = f"""
    <div style="text-align:center; font-family:'Press Start 2P', monospace; color:white; background:#1e1e2e; padding:25px; border:4px solid #ff2a6d; height:220px; position:relative;">
        <p style="font-size:13px; line-height:1.5; color:#05d9e8;">{PREGUNTA_SORPRESA}</p>
        <button onclick="aceptar()" style="font-family:'Press Start 2P', monospace; background:#00e676; color:#000; border:3px solid #fff; padding:12px 20px; cursor:pointer; margin-top:15px;">¡SÍ!</button>
        <button id="btnNo" onmouseover="mover()" ontouchstart="mover()" style="font-family:'Press Start 2P', monospace; background:#ff2a6d; color:#fff; border:3px solid #fff; padding:12px 20px; position:absolute; left:55%; top:115px; transition:0.1s;">NO</button>
        <p id="msg" style="color:#00e676; font-size:12px; margin-top:25px;"></p>
    </div>
    <script>
        function mover() {{
            const btn = document.getElementById('btnNo');
            btn.style.left = Math.floor(Math.random() * 65 + 5) + '%';
            btn.style.top = Math.floor(Math.random() * 130 + 40) + 'px';
        }}
        function aceptar() {{
            document.getElementById('btnNo').style.display = 'none';
            document.getElementById('msg').innerText = '❤️ ¡SABÍA QUE DIRÍAS QUE SÍ! ❤️';
        }}
    </script>
    """
    components.html(html_pregunta, height=280)