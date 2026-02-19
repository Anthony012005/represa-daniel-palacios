import streamlit as st
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
from matplotlib.patches import Polygon
from matplotlib.colors import LinearSegmentedColormap

# ─── Configuración de la página ───────────────────────────────────────────────
st.set_page_config(
    page_title="Represa Daniel Palacios",
    page_icon="🌊",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ─── CSS Global ───────────────────────────────────────────────────────────────
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Orbitron:wght@400;700;900&family=Rajdhani:wght@300;400;600&display=swap');

    /* ── Fondo general ── */
    .stApp {
        background: radial-gradient(ellipse at 20% 0%, #0d2137 0%, #050d1a 50%, #020810 100%);
        color: #c8dff0;
        font-family: 'Rajdhani', sans-serif;
    }

    /* ── Ocultar elementos por defecto de Streamlit ── */
    #MainMenu, footer, header { visibility: hidden; }

    /* ── Sidebar ── */
    section[data-testid="stSidebar"] {
        background: linear-gradient(180deg, #040c18 0%, #071525 100%) !important;
        border-right: 1px solid rgba(74, 144, 226, 0.2);
    }
    section[data-testid="stSidebar"] * { color: #a0c4e0 !important; }
    section[data-testid="stSidebar"] h1,
    section[data-testid="stSidebar"] h2,
    section[data-testid="stSidebar"] h3 {
        color: #4AADE2 !important;
        font-family: 'Orbitron', sans-serif !important;
        font-size: 0.85em !important;
    }

    /* ── Título principal ── */
    h1 {
        font-family: 'Orbitron', sans-serif !important;
        font-weight: 900 !important;
        background: linear-gradient(90deg, #4AADE2, #7EC8E3, #ffffff);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        letter-spacing: 2px;
        font-size: 2em !important;
        margin-bottom: 0 !important;
    }
    h2, h3 {
        font-family: 'Orbitron', sans-serif !important;
        color: #7EC8E3 !important;
        font-size: 1em !important;
        border-bottom: 1px solid rgba(74,144,226,0.25);
        padding-bottom: 6px;
    }

    /* ── Slider ── */
    .stSlider > div > div > div > div { background: #4A90E2 !important; }
    .stSlider label { color: #7EC8E3 !important; font-family: 'Rajdhani', sans-serif !important; }

    /* ── Progress bar ── */
    .stProgress > div > div > div > div {
        background: linear-gradient(90deg, #1a5276, #4A90E2, #7EC8E3) !important;
    }

    /* ── Métricas ── */
    div[data-testid="stMetric"] {
        background: linear-gradient(135deg, rgba(74,144,226,0.08), rgba(10,30,50,0.6));
        border: 1px solid rgba(74,144,226,0.25);
        border-radius: 12px;
        padding: 14px 18px;
        margin-bottom: 10px;
        backdrop-filter: blur(8px);
    }
    div[data-testid="stMetricLabel"] { color: #7EC8E3 !important; font-size: 0.8em; }
    div[data-testid="stMetricValue"] { color: #ffffff !important; font-family: 'Orbitron', sans-serif !important; }
    div[data-testid="stMetricDelta"] { color: #4AADE2 !important; }

    /* ── Separadores ── */
    hr { border-color: rgba(74,144,226,0.2) !important; }

    /* ── Expander ── */
    .streamlit-expanderHeader {
        background: rgba(74,144,226,0.1) !important;
        border: 1px solid rgba(74,144,226,0.2) !important;
        border-radius: 8px !important;
        color: #7EC8E3 !important;
    }

    /* ── Tablas ── */
    .tech-table { width: 100%; border-collapse: collapse; font-size: 0.88em; }
    .tech-table tr:nth-child(even) { background: rgba(74,144,226,0.06); }
    .tech-table td { padding: 7px 10px; border-bottom: 1px solid rgba(74,144,226,0.1); }
    .tech-table td:first-child { color: #7EC8E3; font-weight: 600; }
    .tech-table td:last-child { color: #e0f0ff; }

    /* ── KPI card ── */
    .kpi-card {
        background: linear-gradient(135deg, rgba(74,144,226,0.15), rgba(46,92,138,0.1));
        border: 1px solid rgba(74,144,226,0.35);
        border-radius: 14px;
        padding: 18px;
        margin: 8px 0;
        text-align: center;
        box-shadow: 0 4px 24px rgba(74,144,226,0.15), inset 0 1px 0 rgba(255,255,255,0.05);
        transition: transform 0.2s;
    }
    .kpi-card:hover { transform: translateY(-2px); }
    .kpi-value { font-size: 2.2em; font-weight: bold; color: #4AADE2; font-family: 'Orbitron', sans-serif; line-height: 1.1; }
    .kpi-unit  { font-size: 0.75em; color: #7EC8E3; text-transform: uppercase; letter-spacing: 3px; margin-top: 2px; }
    .kpi-label { font-size: 0.82em; color: #90a8c0; margin-top: 6px; }

    /* ── Banner animado ── */
    .nivel-banner {
        background: linear-gradient(90deg, rgba(10,20,40,0.9), rgba(26,58,92,0.6), rgba(10,20,40,0.9));
        border-left: 3px solid #4A90E2;
        border-radius: 8px;
        padding: 14px 20px;
        margin: 14px 0 20px 0;
        animation: glow 2.5s ease-in-out infinite;
    }
    @keyframes glow {
        0%, 100% { box-shadow: 0 0 8px rgba(74,144,226,0.3); }
        50%       { box-shadow: 0 0 22px rgba(74,144,226,0.65); }
    }

    /* ── Fórmulas ── */
    .formula-box {
        background: rgba(4,12,24,0.8);
        border: 1px solid rgba(74,144,226,0.2);
        border-radius: 10px;
        padding: 16px;
        margin: 6px 0;
    }
</style>
""", unsafe_allow_html=True)

# ─── Constantes ───────────────────────────────────────────────────────────────
gamma_agua    = 9810.0   # N/m³
altura_total  = 170.0    # m
ancho_base    = 120.0    # m
ancho_coron   = 10.0     # m

# ─── Encabezado ───────────────────────────────────────────────────────────────
st.markdown("# 🌊 REPRESA DANIEL PALACIOS")
st.markdown("<p style='color:#5a8ab0; font-family:Rajdhani; font-size:1.05em; margin-top:-8px;'>Embalse de Amaluza · Complejo Hidroeléctrico Paute Integral · Ecuador</p>", unsafe_allow_html=True)

# ─── Sidebar ──────────────────────────────────────────────────────────────────
with st.sidebar:
    st.markdown("### ⚡ DATOS TÉCNICOS")
    st.markdown("""
    <table class="tech-table">
        <tr><td>Tipo</td><td>Arco-gravedad hormigón</td></tr>
        <tr><td>Río</td><td>Paute, Azuay</td></tr>
        <tr><td>Altura</td><td>170 m</td></tr>
        <tr><td>Longitud corona</td><td>420 m</td></tr>
        <tr><td>Cota coronación</td><td>1,994 m.s.n.m.</td></tr>
        <tr><td>Vol. hormigón</td><td>1,188,215 m³</td></tr>
        <tr><td>Nivel máx. normal</td><td>1,994 m.s.n.m.</td></tr>
        <tr><td>Descarga máx.</td><td>7,724 m³/s</td></tr>
        <tr><td>Compuertas</td><td>6 radiales</td></tr>
    </table>
    """, unsafe_allow_html=True)

    st.markdown("---")
    st.markdown("### 📐 FÓRMULAS CLAVE")
    st.latex(r"F = \tfrac{1}{2}\,\gamma\,h^2\,b")
    st.latex(r"y_c = \tfrac{2h}{3} \text{ (desde sup.)}")
    st.latex(r"P = \gamma \cdot h")

    st.markdown("---")
    st.markdown("<p style='font-size:0.75em; color:#3a6080; text-align:center;'>Simulación con datos técnicos reales<br>CELEC EP</p>", unsafe_allow_html=True)

# ─── Slider ───────────────────────────────────────────────────────────────────
st.markdown("### 🎚️ CONTROL DEL NIVEL DEL AGUA")
nivel_agua = st.slider(
    "Nivel del agua desde la base (metros)",
    min_value=0.0, max_value=170.0, value=120.0, step=0.5,
    help="Mueva el slider para cambiar el nivel del embalse"
)

# ─── Cálculos ─────────────────────────────────────────────────────────────────
porcentaje = (nivel_agua / altura_total) * 100

if nivel_agua > 0:
    h_centroide    = (2 * nivel_agua) / 3
    ancho_sup      = 10.0
    fuerza_N       = 0.5 * gamma_agua * (nivel_agua ** 2) * ancho_sup
    fuerza_MN      = fuerza_N / 1e6
    presion_fondo  = gamma_agua * nivel_agua / 1000   # kPa
    brazo          = nivel_agua / 3
    momento_GNm    = (fuerza_N * brazo) / 1e9
    volumen_hm3    = 500 * 10000 * nivel_agua / 1e6
else:
    h_centroide = fuerza_MN = presion_fondo = momento_GNm = volumen_hm3 = 0.0

# ─── Banner de estado ─────────────────────────────────────────────────────────
if porcentaje < 30:
    estado_txt, estado_color = "🟡 NIVEL BAJO", "#f0a500"
elif porcentaje < 70:
    estado_txt, estado_color = "🟢 NIVEL NORMAL", "#27ae60"
elif porcentaje < 90:
    estado_txt, estado_color = "🟠 NIVEL ALTO", "#e67e22"
else:
    estado_txt, estado_color = "🔴 NIVEL CRÍTICO", "#e74c3c"

st.markdown(f"""
<style>
@keyframes glow_estado {{
    0%, 100% {{ box-shadow: 0 0 8px {estado_color}55; border-left-color: {estado_color}; }}
    50%       {{ box-shadow: 0 0 28px {estado_color}cc; border-left-color: {estado_color}; }}
}}
</style>
<div class="nivel-banner" style="animation: glow_estado 2.5s ease-in-out infinite; border-left-color: {estado_color};">
    <span style="font-family:'Orbitron';font-size:1.15em;color:#4AADE2;font-weight:700;">
        {nivel_agua:.1f} m
    </span>
    <span style="color:#6a9ab0;font-size:0.95em;"> — {porcentaje:.1f}% de capacidad &nbsp;|&nbsp; </span>
    <span style="color:{estado_color};font-weight:600;">{estado_txt}</span>
</div>
""", unsafe_allow_html=True)

# ─── Layout principal ─────────────────────────────────────────────────────────
col_main, col_side = st.columns([3, 1])

# ══════════════════════════════════════════════════════════
#  COLUMNA IZQUIERDA — Gráfico principal + gráfico presiones
# ══════════════════════════════════════════════════════════
with col_main:

    # ── Gráfico principal ─────────────────────────────────
    plt.style.use('dark_background')
    fig, ax = plt.subplots(figsize=(12, 7.5), facecolor='#050d1a')
    ax.set_facecolor('#070f1e')

    # Suelo / fundación
    suelo_x = [-70, ancho_base + 10, ancho_base + 10, -70]
    suelo_y = [-10, -10, 0, 0]
    ax.fill(suelo_x, suelo_y, color='#3a2a15', zorder=1)
    ax.fill_between([-70, ancho_base + 10], [-10, -10], [0, 0],
                    color='#2a1a08', alpha=0.6, zorder=2)
    # Textura granodiorita (puntos)
    np.random.seed(42)
    xg = np.random.uniform(-65, ancho_base + 5, 200)
    yg = np.random.uniform(-9, -0.5, 200)
    ax.scatter(xg, yg, s=1.5, color='#6a5035', alpha=0.5, zorder=3)

    # Agua (capas degradadas)
    if nivel_agua > 0:
        n_capas = 20
        for i in range(n_capas):
            y0 = nivel_agua * i / n_capas
            y1 = nivel_agua * (i + 1) / n_capas
            alpha_capa = 0.25 + 0.45 * (i / n_capas)
            color_capa = (
                0.05 + 0.25 * (i / n_capas),
                0.35 + 0.20 * (i / n_capas),
                0.55 + 0.30 * (i / n_capas)
            )
            ax.fill_between([-50, 0], [y0, y0], [y1, y1],
                            color=color_capa, alpha=alpha_capa, zorder=4)

        # Ondas en la superficie
        x_ola = np.linspace(-50, 0, 300)
        for ola_offset, ola_amp, ola_alpha in [(0, 0.5, 0.8), (0.3, 0.3, 0.5), (0.6, 0.2, 0.3)]:
            y_ola = nivel_agua + ola_amp * np.sin(2 * np.pi * (x_ola / 15) + ola_offset * np.pi)
            ax.fill_between(x_ola, nivel_agua, y_ola,
                            color='#7EC8E3', alpha=ola_alpha * 0.3, zorder=5)
        ax.plot([-50, 0], [nivel_agua, nivel_agua],
                color='#7EC8E3', lw=1.5, alpha=0.9, zorder=6,
                label=f'Nivel: {nivel_agua:.1f} m')

        # Reflejo en el agua
        ax.fill_between([-50, 0], [nivel_agua - 3, nivel_agua - 3], [nivel_agua, nivel_agua],
                        color='white', alpha=0.04, zorder=5)

    # Presa (perfil arco-gravedad con gradiente)
    presa_pts = np.array([
        [0,               0],
        [ancho_base,      0],
        [ancho_base - 30, altura_total],
        [ancho_coron,     altura_total],
    ])
    n_seg = 40
    for i in range(n_seg):
        t0, t1 = i / n_seg, (i + 1) / n_seg
        p0 = presa_pts[0] * (1 - t0) + presa_pts[1] * t0   # base izq → der
        p1 = presa_pts[3] * (1 - t0) + presa_pts[2] * t0   # coron izq → der
        q0 = presa_pts[0] * (1 - t1) + presa_pts[1] * t1
        q1 = presa_pts[3] * (1 - t1) + presa_pts[2] * t1
        brightness = 0.30 + 0.20 * t0
        ax.fill([p0[0], q0[0], q1[0], p1[0]],
                [p0[1], q0[1], q1[1], p1[1]],
                color=(brightness, brightness + 0.05, brightness + 0.08),
                zorder=7)
    # Borde presa
    presa_border = Polygon(presa_pts, fill=False, edgecolor='#8aaabb', lw=1.5, zorder=8)
    ax.add_patch(presa_border)
    # Líneas de hormigón (simulación)
    for yy in np.arange(0, altura_total, 15):
        ax.plot([np.interp(yy, [0, altura_total], [0, ancho_coron]),
                 np.interp(yy, [0, altura_total], [ancho_base, ancho_base - 30])],
                [yy, yy], color='#3a5060', lw=0.4, alpha=0.5, zorder=8)

    # Diagrama de presiones (triángulo)
    if nivel_agua > 0:
        escala_presion = 28 * (nivel_agua / altura_total)
        presion_tri = Polygon(
            [[0, 0], [-escala_presion, 0], [0, nivel_agua]],
            facecolor='#e74c3c', alpha=0.18,
            edgecolor='#e74c3c', lw=1.5, linestyle='--', zorder=9,
            label='Diagrama de presiones'
        )
        ax.add_patch(presion_tri)
        # Líneas horizontales de presión
        for frac in np.linspace(0.1, 0.9, 8):
            p_x = -escala_presion * (1 - frac)
            p_y = nivel_agua * frac
            ax.plot([p_x, 0], [p_y, p_y], color='#e74c3c', lw=0.6, alpha=0.4, zorder=9)

        # Centroide de presión
        cy = nivel_agua / 3
        ax.plot(-10, cy, 'o', ms=12, color='#f39c12', zorder=12,
                markeredgecolor='white', markeredgewidth=1.5,
                label=f'Centroide presión')
        ax.annotate(
            f'  Centroide\n  {h_centroide:.2f} m',
            xy=(-10, cy), xytext=(-42, cy + 18),
            fontsize=9, color='#f39c12',
            bbox=dict(boxstyle='round,pad=0.5', facecolor='#1a0d00',
                      edgecolor='#f39c12', alpha=0.85),
            arrowprops=dict(arrowstyle='->', color='#f39c12', lw=1.8),
            zorder=13
        )

        # Flecha fuerza resultante (en h/3 desde el fondo)
        ax.annotate('', xy=(15, cy), xytext=(-4, cy),
                    arrowprops=dict(arrowstyle='->', color='#e67e22',
                                   lw=3, mutation_scale=20), zorder=12)
        ax.text(16, cy + 3, f'F = {fuerza_MN:.1f} MN',
                fontsize=9, color='#e67e22', fontweight='bold', zorder=12)

    # Cotas de referencia
    ax.axhline(0,            color='#8b6914', lw=2, alpha=0.8, zorder=10)
    ax.axhline(altura_total, color='#27ae60', lw=1.5, linestyle='--', alpha=0.6, zorder=10)

    # Cotas laterales (escala izquierda)
    for marca in range(0, int(altura_total) + 1, 20):
        ax.plot([-52, -50], [marca, marca], color='#4AADE2', lw=1, alpha=0.7, zorder=11)
        ax.text(-56, marca, f'{marca}', ha='right', va='center',
                fontsize=7.5, color='#4AADE2', alpha=0.8, zorder=11)

    # Coronación — etiqueta sin flecha, 14 unidades arriba, más a la izquierda
    ax.text(ancho_base - 55, altura_total + 14, 'Coronación  1,994 m.s.n.m.',
            fontsize=8, color='#27ae60', va='center', zorder=11)

    # Grid sutil
    ax.grid(True, alpha=0.07, linestyle=':', color='#4A90E2', linewidth=0.7)

    ax.set_xlabel('Distancia horizontal (m)', fontsize=10, color='#6a9ab0')
    ax.set_ylabel('Altura (m)', fontsize=10, color='#6a9ab0')
    ax.set_title('')   # Sin título en el gráfico
    ax.tick_params(colors='#4a7a9b', labelsize=8)
    for spine in ax.spines.values():
        spine.set_edgecolor('#1a3a5c')

    ax.set_xlim(-72, ancho_base + 30)
    ax.set_ylim(-12, altura_total + 22)
    ax.set_aspect('equal')

    # Leyenda FUERA del gráfico — debajo
    handles = [
        mpatches.Patch(facecolor='#2a5070', edgecolor='#7EC8E3', label='Agua embalsada'),
        mpatches.Patch(facecolor='#4a6070', edgecolor='#8aaabb', label='Presa hormigón'),
        mpatches.Patch(facecolor='#e74c3c', alpha=0.4, label='Diagrama de presiones'),
        plt.Line2D([0], [0], marker='o', color='w', markerfacecolor='#f39c12',
                   markersize=9, label='Centroide de presión'),
    ]
    ax.legend(handles=handles, loc='upper center',
              bbox_to_anchor=(0.5, -0.08),
              ncol=4, fontsize=8.5,
              facecolor='#050d1a', edgecolor='#2a5a8a',
              labelcolor='#c0d8e8', framealpha=0.85)

    plt.tight_layout()
    st.pyplot(fig)
    plt.close(fig)




# ══════════════════════════════════════════════════════════
#  COLUMNA DERECHA — KPIs
# ══════════════════════════════════════════════════════════
with col_side:
    st.markdown("### 📊 RESULTADOS")

    # Barra de progreso
    st.markdown(f"<p style='color:#7EC8E3;font-size:0.8em;margin-bottom:4px;'>Nivel de llenado</p>", unsafe_allow_html=True)
    st.progress(min(porcentaje / 100, 1.0))

    # KPI Cards — solo los 3 solicitados
    kpis = [
        ("🌊", f"{nivel_agua:.2f}", "m", "Nivel del agua"),
        ("📍", f"{h_centroide:.2f}", "m", "Centroide de presión"),
        ("💪", f"{fuerza_MN:.2f}", "MN", "Fuerza hidrostática total"),
    ]
    for icon, val, unit, label in kpis:
        st.markdown(f"""
        <div class="kpi-card">
            <div style="font-size:1.4em;">{icon}</div>
            <div class="kpi-value">{val}</div>
            <div class="kpi-unit" style="font-size:1em; letter-spacing:1px; text-transform:none;">{unit}</div>
            <div class="kpi-label">{label}</div>
        </div>
        """, unsafe_allow_html=True)

    # Alerta dinámica
    st.markdown("---")
    if porcentaje >= 90:
        st.markdown("""
        <div style="background:rgba(231,76,60,0.15);border:1px solid #e74c3c;
             border-radius:10px;padding:12px;text-align:center;">
            <b style="color:#e74c3c;">⚠️ NIVEL CRÍTICO</b><br>
            <span style="font-size:0.8em;color:#c0a0a0;">
            Activar vertederos de emergencia.<br>Cota límite: 1,989 m.s.n.m.
            </span>
        </div>""", unsafe_allow_html=True)
    elif porcentaje >= 70:
        st.markdown("""
        <div style="background:rgba(230,126,34,0.12);border:1px solid #e67e22;
             border-radius:10px;padding:12px;text-align:center;">
            <b style="color:#e67e22;">⚠️ NIVEL ALTO</b><br>
            <span style="font-size:0.8em;color:#c0a0a0;">Monitoreo continuo recomendado.</span>
        </div>""", unsafe_allow_html=True)
    elif nivel_agua > 0:
        st.markdown("""
        <div style="background:rgba(39,174,96,0.1);border:1px solid #27ae60;
             border-radius:10px;padding:12px;text-align:center;">
            <b style="color:#27ae60;">✅ OPERACIÓN NORMAL</b><br>
            <span style="font-size:0.8em;color:#90b090;">Todos los parámetros en rango seguro.</span>
        </div>""", unsafe_allow_html=True)

# ─── Sección de fórmulas expandible ───────────────────────────────────────────
st.markdown("---")
with st.expander("📘 FUNDAMENTOS TEÓRICOS — Hidrostática de Presas"):
    c1, c2, c3 = st.columns(3)
    with c1:
        st.markdown("#### Fuerza hidrostática")
        st.latex(r"F = \frac{1}{2}\,\gamma\,h^2\,b")
        st.markdown("""
        - **F** = Fuerza hidrostática (N)
        - **γ** = Peso específico del agua = 9,810 N/m³
        - **h** = Altura del agua (m)
        - **b** = Ancho de la superficie (m)
        """)
        if nivel_agua > 0:
            st.info(f"**Resultado:** {fuerza_MN:.2f} MN")

    with c2:
        st.markdown("#### Centroide de presión")
        st.latex(r"y_c = \frac{2h}{3} \quad \text{(desde sup.)}")
        st.latex(r"y_c = \frac{h}{3}  \quad \text{(desde fondo)}")
        st.markdown("""
        Para una superficie vertical rectangular con agua hasta la superficie.
        El centroide de *presión* siempre está más abajo que el centroide geométrico.
        """)
        if nivel_agua > 0:
            st.info(f"**Resultado:** {h_centroide:.2f} m desde la superficie")

    with c3:
        st.markdown("#### Presión hidrostática")
        st.latex(r"P = \gamma \cdot h")
        st.markdown("""
        La presión varía **linealmente** con la profundidad. A mayor profundidad, mayor presión.
        """)
        if nivel_agua > 0:
            st.info(f"**En el fondo:** {presion_fondo:.1f} kPa = {presion_fondo/101.325:.2f} atm")

# ─── Footer ───────────────────────────────────────────────────────────────────
st.markdown("""
<div style='text-align:center;padding:20px 0 10px 0;'>
    <p style='color:#2a5070;font-size:0.8em;font-family:Rajdhani;'>
        <b style='color:#3a6a90;'>Represa Daniel Palacios (Embalse de Amaluza)</b> ·
        170 m de altura · Una de las presas más altas de Sudamérica<br>
        Complejo Hidroeléctrico Paute Integral · CELEC EP · Ecuador
    </p>
    <p style='color:#4AADE2;font-size:1em;font-family:Orbitron,sans-serif;letter-spacing:2px;margin-top:6px;'>
        ✦ Anthony Alajo ✦
    </p>
</div>
""", unsafe_allow_html=True)