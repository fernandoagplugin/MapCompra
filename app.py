import streamlit as st
import requests
import math
import time

# 1. Configuração da página (Mobile-First)
st.set_page_config(
    page_title="MapCompra 🛒",
    page_icon="🛒",
    layout="centered",
    initial_sidebar_state="collapsed"
)

# 2. CSS Personalizado (Tela Unificada Branca + Alto Contraste + Botões Vermelhos com Relevo)
st.markdown("""
    <style>
    :root {
        color-scheme: light;
    }

    html, body, .stApp {
        background-color: #FFFFFF !important;
        color: #1E1E1E !important;
        margin: 0 !important;
        padding: 0 !important;
    }

    .block-container {
        width: 100% !important;
        max-width: 420px !important;
        min-height: 100vh !important;
        background-color: #FFFFFF !important;
        color: #1E1E1E !important;
        padding: 1.5rem 1.25rem 2.5rem 1.25rem !important;
        border-radius: 0px !important;
        box-shadow: none !important;
        margin: 0 auto !important;
    }

    .block-container p,
    .block-container label,
    .block-container li,
    .block-container h1,
    .block-container h2,
    .block-container h3,
    .block-container h4 {
        color: #1E1E1E !important;
    }

    [data-testid="stCaptionContainer"],
    [data-testid="stCaptionContainer"] * {
        color: #4A4A4A !important;
        opacity: 1 !important;
        font-size: 0.84rem !important;
        font-weight: 500 !important;
    }

    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    header {visibility: hidden;}

    .splash-wrap {
        background-color: #FFFFFF;
        width: 100%;
        min-height: 82vh;
        display: flex;
        flex-direction: column;
        align-items: center;
        justify-content: center;
        padding: 2rem 1rem;
        text-align: center;
    }

    @keyframes carrinhoSurge {
        0% {
            opacity: 0;
            transform: translateX(-36px) scale(0.88);
        }
        70% {
            opacity: 1;
            transform: translateX(4px) scale(1.03);
        }
        100% {
            opacity: 1;
            transform: translateX(0px) scale(1);
        }
    }

    @keyframes nomeAparece {
        0%, 42% {
            opacity: 0;
            transform: translateY(10px);
        }
        100% {
            opacity: 1;
            transform: translateY(0px);
        }
    }

    .splash-cart {
        color: #E53935;
        animation: carrinhoSurge 0.7s cubic-bezier(0.22, 1, 0.36, 1) forwards;
    }

    .splash-title {
        color: #E53935;
        font-size: 2.1rem;
        font-weight: 900;
        letter-spacing: -0.5px;
        margin-top: 12px;
        animation: nomeAparece 1.35s ease-out forwards;
    }

    @media (prefers-reduced-motion: reduce) {
        .splash-cart, .splash-title {
            animation: none;
            opacity: 1;
            transform: none;
        }
    }

    .main-title {
        color: #E53935 !important;
        font-size: 1.8rem;
        font-weight: 800;
        text-align: center;
        margin-bottom: 4px;
    }

    .sub-title {
        color: #4A4A4A !important;
        font-size: 0.95rem;
        text-align: center;
        margin-bottom: 18px;
    }

    .card-box {
        background-color: #FFFFFF;
        color: #1E1E1E;
        border: 1px solid #E5E5E5;
        border-radius: 14px;
        padding: 16px;
        box-shadow: 0px 2px 8px rgba(0, 0, 0, 0.04);
        margin-bottom: 12px;
    }

    div.stButton > button,
    div[data-testid="stFormSubmitButton"] > button {
        background-color: #C62828 !important;
        background-image: none !important;
        color: #FFFFFF !important;
        font-weight: 700 !important;
        font-size: 0.9rem !important;
        border: 1px solid #B71C1C !important;
        border-top: 1px solid #E53935 !important;
        border-bottom: 4px solid #8E0000 !important;
        border-radius: 10px !important;
        padding: 8px 10px !important;
        width: 100% !important;
        box-shadow: 0 3px 6px rgba(142, 0, 0, 0.20) !important;
        transition: transform 0.12s ease, background-color 0.15s ease, border-bottom-width 0.12s ease !important;
    }

    div.stButton > button *,
    div[data-testid="stFormSubmitButton"] > button * {
        color: #FFFFFF !important;
    }

    div.stButton > button:hover,
    div[data-testid="stFormSubmitButton"] > button:hover {
        background-color: #B71C1C !important;
        background-image: none !important;
        color: #FFFFFF !important;
    }

    div.stButton > button:hover *,
    div[data-testid="stFormSubmitButton"] > button:hover * {
        color: #FFFFFF !important;
    }

    div.stButton > button:active,
    div[data-testid="stFormSubmitButton"] > button:active {
        background-color: #8E0000 !important;
        background-image: none !important;
        color: #FFFFFF !important;
        border-bottom-width: 2px !important;
        transform: translateY(2px) !important;
    }

    div.stButton > button:active *,
    div[data-testid="stFormSubmitButton"] > button:active * {
        color: #FFFFFF !important;
    }

    .qtd-display {
        text-align: center;
        font-weight: 800;
        font-size: 1rem;
        color: #1E1E1E !important;
        padding-top: 6px;
    }

    .badge-orange {
        background-color: #FFF3E0;
        color: #C43E00 !important;
        font-weight: bold;
        padding: 3px 10px;
        border-radius: 20px;
        font-size: 0.8rem;
        display: inline-block;
        margin-bottom: 6px;
    }

    .price-tag {
        font-size: 1.2rem;
        font-weight: 800;
        color: #1B5E20 !important;
    }

    .address-text {
        color: #3D3D3D !important;
        font-size: 0.82rem;
        margin-top: 4px;
        margin-bottom: 6px;
    }

    .info-pagamento {
        font-size: 0.78rem;
        color: #3D3D3D !important;
        margin-top: 6px;
        background-color: #FAFAFA;
        padding: 6px 10px;
        border-radius: 6px;
        border-left: 3px solid #FF6F00;
    }
    </style>
""", unsafe_allow_html=True)

# 3. Base de Dados Oficial com Unidades e Endereços Reais Fixos
REDES_SUPERMERCADOS_REAIS = [
    {
        "nome": "Supermercado Bergamini",
        "endereco": "Av. Luis Stamatis, 431 - Jaçanã, São Paulo - SP",
        "lat": -23.4682,
        "lon": -46.5741,
        "preco_base_fator": 1.00
    },
    {
        "nome": "Assaí Atacadista",
        "endereco": "Av. Senador José Ermírio de Moraes, 100 - Jaçanã, São Paulo - SP",
        "lat": -23.4721,
        "lon": -46.5802,
        "preco_base_fator": 0.98
    },
    {
        "nome": "Giga Atacado",
        "endereco": "Av. Nova Cantareira, 5300 - Tremembé, São Paulo - SP",
        "lat": -23.4555,
        "lon": -46.6145,
        "preco_base_fator": 1.02
    },
    {
        "nome": "Atacadão",
        "endereco": "Av. Otaviano Alves de Lima, 1828 - Limão, São Paulo - SP",
        "lat": -23.5125,
        "lon": -46.6710,
        "preco_base_fator": 0.96
    },
    {
        "nome": "Sonda Supermercados",
        "endereco": "R. Voluntários da Pátria, 3530 - Santana, São Paulo - SP",
        "lat": -23.4980,
        "lon": -46.6255,
        "preco_base_fator": 1.10
    },
    {
        "nome": "Tenda Atacado",
        "endereco": "Av. Inajar de Sousa, 3500 - Limão, São Paulo - SP",
        "lat": -23.4920,
        "lon": -46.6820,
        "preco_base_fator": 0.99
    }
]

# Referências regionais de fallback (evita jogar para o Centro quando o Nominatim falha)
FALLBACK_BAIRROS_SP = {
    "jardim joana d'arc": (-23.4665, -46.5910, "Jardim Joana D'Arc (Zona Norte)"),
    "jaçanã": (-23.4675, -46.5770, "Jaçanã (Zona Norte)"),
    "tremembé": (-23.4570, -46.6120, "Tremembé (Zona Norte)"),
    "santana": (-23.5015, -46.6260, "Santana (Zona Norte)"),
    "limão": (-23.5040, -46.6740, "Limão (Zona Norte)"),
    "perdizes": (-23.5365, -46.6745, "Perdizes (Zona Oeste)"),
}
FALLBACK_ZONA_NORTE_SP = (-23.4750, -46.5950, "Zona Norte - São Paulo")
FALLBACK_CENTRO_SP = (-23.5505, -46.6333, "Centro - São Paulo")


# Funções de Apoio Geográfico Robustas (ViaCEP + Nominatim + Fallback Regional)
@st.cache_data(ttl=300, show_spinner=False)
def consultar_viacep(cep_string):
    cep_limpo = "".join(filter(str.isdigit, str(cep_string)))
    if len(cep_limpo) != 8:
        return None
    try:
        url = f"https://viacep.com.br/ws/{cep_limpo}/json/"
        response = requests.get(url, timeout=2.5)
        if response.status_code == 200:
            data = response.json()
            if "erro" not in data:
                return data
    except Exception:
        pass
    return None


@st.cache_data(ttl=300, show_spinner=False)
def buscar_lat_lon_nominatim(query_text):
    headers = {"User-Agent": "MapCompraApp/1.0 (contato@mapcompra.local)"}
    try:
        url = (
            "https://nominatim.openstreetmap.org/search"
            f"?q={requests.utils.quote(query_text)}&format=json&limit=1"
        )
        response = requests.get(url, headers=headers, timeout=2.5)
        if response.status_code == 200:
            data = response.json()
            if data:
                return float(data[0]["lat"]), float(data[0]["lon"])
    except Exception:
        pass
    return None, None


def fallback_por_bairro(bairro, cidade, cep_limpo):
    bairro_norm = (bairro or "").strip().lower()
    for chave, coords in FALLBACK_BAIRROS_SP.items():
        if chave in bairro_norm:
            return coords[0], coords[1], coords[2]

    if (cidade or "").strip().lower() == "são paulo":
        if cep_limpo.startswith(("02", "07")):
            return FALLBACK_ZONA_NORTE_SP

    return FALLBACK_CENTRO_SP


@st.cache_data(ttl=300, show_spinner=False)
def obter_coordenadas_precisas(cep_string):
    cep_limpo = "".join(filter(str.isdigit, str(cep_string)))
    dados_cep = consultar_viacep(cep_limpo)
    if not dados_cep:
        lat, lon, origem = FALLBACK_CENTRO_SP
        return lat, lon, None, origem

    logradouro = dados_cep.get("logradouro", "")
    bairro = dados_cep.get("bairro", "")
    cidade = dados_cep.get("localidade", "São Paulo")
    uf = dados_cep.get("uf", "SP")

    if logradouro:
        lat, lon = buscar_lat_lon_nominatim(f"{logradouro}, {bairro}, {cidade}, {uf}, Brazil")
        if lat is not None and lon is not None:
            return lat, lon, dados_cep, f"{logradouro} - {bairro}"

    if bairro:
        lat, lon = buscar_lat_lon_nominatim(f"{bairro}, {cidade}, {uf}, Brazil")
        if lat is not None and lon is not None:
            return lat, lon, dados_cep, f"{bairro}, {cidade}"

    lat, lon, origem_fb = fallback_por_bairro(bairro, cidade, cep_limpo)
    return lat, lon, dados_cep, f"{origem_fb} (estimado)"


def calcular_distancia_haversine(lat1, lon1, lat2, lon2):
    R = 6371.0
    dlat = math.radians(lat2 - lat1)
    dlon = math.radians(lon2 - lon1)
    a = (
        math.sin(dlat / 2) ** 2
        + math.cos(math.radians(lat1))
        * math.cos(math.radians(lat2))
        * math.sin(dlon / 2) ** 2
    )
    c = 2 * math.asin(math.sqrt(a))
    return R * c


def gerar_lojas_com_distancia_real(cep, raio_busca):
    lat_user, lon_user, dados_cep, origem_coord = obter_coordenadas_precisas(cep)

    lojas_calculadas = []
    for loja in REDES_SUPERMERCADOS_REAIS:
        dist = calcular_distancia_haversine(lat_user, lon_user, loja["lat"], loja["lon"])

        if dist <= raio_busca:
            preco_base_cesta = 280.00 * loja["preco_base_fator"]
            lojas_calculadas.append({
                "nome": loja["nome"],
                "endereco": loja["endereco"],
                "distancia_km": round(dist, 2),
                "preco_cesta": round(preco_base_cesta, 2),
                "fator_custom": loja["preco_base_fator"]
            })

    lojas_calculadas = sorted(lojas_calculadas, key=lambda x: x["distancia_km"])
    return lojas_calculadas, dados_cep, origem_coord


# 4. Dados dos Produtos
ITENS_CESTA_OFICIAL = [
    "🍚 Arroz (5 kg)",
    "🫘 Feijão (4,5 kg)",
    "🥩 Carne bovina (4,5 kg)",
    "🥖 Pão francês (6 kg)",
    "🥛 Leite longa vida (6 L)",
    "🍅 Tomate (3 kg)",
    "🥔 Batata (6 kg)",
    "🍌 Banana (1,3 kg / 1 dúzia)",
    "☕ Café em pó (500 g)",
    "🌾 Farinha de trigo (1,5 kg)",
    "🧈 Manteiga/Margarina (750 g)",
    "🍬 Açúcar cristal (3 kg)",
    "🛢️ Óleo de soja (900 ml)"
]

CATALOGO_ESTENDIDO = {
    "Mercearia Básica": [
        {"id": "arroz", "nome": "Arroz Tipo 1", "variacoes": {"Pacote 1kg": 6.50, "Pacote 5kg": 28.90}},
        {"id": "feijao", "nome": "Feijão Carioca", "variacoes": {"Pacote 1kg": 8.50, "Pacote 2kg": 16.20}},
        {"id": "oleo", "nome": "Óleo de Soja", "variacoes": {"Garrafa 900ml": 6.80}},
        {"id": "acucar", "nome": "Açúcar Refinado", "variacoes": {"Pacote 1kg": 4.50, "Pacote 5kg": 21.00}},
        {"id": "cafe", "nome": "Café Torrado e Moído", "variacoes": {"Embalagem 250g": 9.90, "Embalagem 500g": 18.90}},
        {"id": "macarrao", "nome": "Macarrão Esparguete", "variacoes": {"Pacote 500g": 4.20, "Pacote 1kg": 7.90}}
    ],
    "Limpeza": [
        {"id": "sabao_em_po", "nome": "Sabão em Pó", "variacoes": {"Caixa 800g": 11.90, "Caixa 1,6kg": 22.50, "Saco 3kg": 39.90}},
        {"id": "detergente", "nome": "Detergente Líquido", "variacoes": {"Frasco 500ml": 2.60}},
        {"id": "amaciante", "nome": "Amaciante Concentrado", "variacoes": {"Frasco 500ml": 9.50, "Frasco 1.5L": 24.90}},
        {"id": "papel_higienico", "nome": "Papel Higiénico", "variacoes": {"Pacote 4 rolos": 7.50, "Pacote 12 rolos": 19.90, "Pacote 24 rolos": 36.90}}
    ],
    "Higiene Pessoal": [
        {"id": "sabonete", "nome": "Sabonete em Barra", "variacoes": {"Unidade 85g": 2.50, "Pack 6 unidades": 13.50}},
        {"id": "creme_dental", "nome": "Creme Dental", "variacoes": {"Tubo 70g": 3.90, "Tubo 90g": 4.90, "Pack Triplo (3x90g)": 12.90}}
    ]
}

# 5. Estado da Sessão
if "splash_done" not in st.session_state:
    st.session_state.splash_done = False
if "step" not in st.session_state:
    st.session_state.step = "location_setup"
if "basket_type" not in st.session_state:
    st.session_state.basket_type = None
if "custom_basket" not in st.session_state:
    st.session_state.custom_basket = {}
if "user_cep" not in st.session_state:
    st.session_state.user_cep = "05005030"
if "dados_endereco" not in st.session_state:
    st.session_state.dados_endereco = None
if "search_radius" not in st.session_state:
    st.session_state.search_radius = 15

# ==========================================
# ABERTURA ANIMADA (1X POR SESSÃO)
# ==========================================
if not st.session_state.splash_done:
    splash_placeholder = st.empty()
    splash_placeholder.markdown("""
        <div class="splash-wrap">
            <div class="splash-cart">
                <svg width="82" height="82" viewBox="0 0 24 24" fill="none" stroke="#E53935" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round">
                    <circle cx="9" cy="21" r="1.4" fill="#E53935"></circle>
                    <circle cx="20" cy="21" r="1.4" fill="#E53935"></circle>
                    <path d="M1 1h4l2.68 13.39a2 2 0 0 0 2 1.61h9.72a2 2 0 0 0 1.95-1.57L23 6H6"></path>
                </svg>
            </div>
            <div class="splash-title">MapCompra</div>
        </div>
    """, unsafe_allow_html=True)
    time.sleep(1.35)
    splash_placeholder.empty()
    st.session_state.splash_done = True
    st.rerun()

# ==========================================
# TELA 1: CONFIGURAÇÃO DE LOCALIZAÇÃO
# ==========================================
if st.session_state.step == "location_setup":
    st.markdown('<div class="main-title">MapCompra 🛒📍</div>', unsafe_allow_html=True)
    st.markdown('<div class="sub-title">Insira o seu CEP para calcular a distância exata até os atacarejos.</div>', unsafe_allow_html=True)

    with st.form("form_localizacao"):
        cep_input = st.text_input("Digite seu CEP (apenas números):", value=st.session_state.user_cep)
        radius_input = st.slider(
            "Raio máximo de busca (km):",
            min_value=1,
            max_value=30,
            value=st.session_state.search_radius,
            step=1
        )
        submitted = st.form_submit_button("Continuar para Escolha de Cesta ➔")

    if submitted:
        st.session_state.user_cep = cep_input
        st.session_state.search_radius = radius_input
        info_cep = consultar_viacep(cep_input)
        st.session_state.dados_endereco = info_cep
        if not info_cep:
            st.warning("⚠️ CEP não encontrado ou inválido; usando referência padrão se necessário.")
        st.session_state.step = "basket_selection"
        st.rerun()

# ==========================================
# TELA 2: SELEÇÃO DO TIPO DE CESTA
# ==========================================
elif st.session_state.step == "basket_selection":
    st.markdown('<div class="main-title">Simulador de Cesta 🛍️</div>', unsafe_allow_html=True)
    st.markdown('<div class="sub-title">Como prefere montar a sua compra hoje?</div>', unsafe_allow_html=True)

    if st.session_state.dados_endereco:
        end = st.session_state.dados_endereco
        st.caption(f"📍 Região: {end.get('bairro', 'Centro')} - {end.get('localidade')}/{end.get('uf')} (até {st.session_state.search_radius} km)")

    st.markdown("""
        <div class="card-box">
            <span class="badge-orange">🇧🇷 Padrão Oficial do Governo</span>
            <h4 style="margin: 5px 0; color: #E53935 !important;">Cesta Básica Nacional (13 Itens)</h4>
            <p style="color: #4A4A4A !important; font-size: 0.85rem;">Arroz, feijão, carne, óleo, leite, café, açúcar, pão, farinha, macarrão, tomate, batata e manteiga.</p>
        </div>
    """, unsafe_allow_html=True)

    if st.button("Selecionar Cesta Oficial (DIEESE)"):
        st.session_state.basket_type = "oficial"
        st.session_state.step = "results"
        st.rerun()

    st.markdown("<br>", unsafe_allow_html=True)

    st.markdown("""
        <div class="card-box">
            <span class="badge-orange">⚙️ 100% Customizável</span>
            <h4 style="margin: 5px 0; color: #E53935 !important;">Cesta Personalizada</h4>
            <p style="color: #4A4A4A !important; font-size: 0.85rem;">Escolha itens e tamanhos no catálogo estendido (Limpeza, Higiene e mais).</p>
        </div>
    """, unsafe_allow_html=True)

    if st.button("Montar Cesta Customizada"):
        st.session_state.basket_type = "custom"
        if not st.session_state.custom_basket:
            st.session_state.custom_basket = {}
        st.session_state.step = "custom_builder"
        st.rerun()

    st.markdown("<br>", unsafe_allow_html=True)
    if st.button("⬅️ Alterar CEP/Raio"):
        st.session_state.step = "location_setup"
        st.rerun()

# ==========================================
# TELA 3: MONTAGEM DA CESTA CUSTOMIZADA
# ==========================================
elif st.session_state.step == "custom_builder":
    st.markdown('<div class="main-title">Monte sua Cesta 🛒</div>', unsafe_allow_html=True)
    st.markdown('<div class="sub-title">Escolha o tamanho e toque em - ou + para ajustar:</div>', unsafe_allow_html=True)

    categorias = list(CATALOGO_ESTENDIDO.keys())
    tabs = st.tabs(categorias)

    for i, cat in enumerate(categorias):
        with tabs[i]:
            for prod in CATALOGO_ESTENDIDO[cat]:
                p_id = prod["id"]
                p_nome = prod["nome"]
                lista_pesos = list(prod["variacoes"].keys())

                col_info, col_stepper = st.columns([2.2, 2.3])

                with col_info:
                    st.markdown(f"**{p_nome}**")
                    peso_sel = st.selectbox(
                        "Opção",
                        options=lista_pesos,
                        key=f"sel_{p_id}",
                        label_visibility="collapsed"
                    )
                    preco_sel = prod["variacoes"][peso_sel]
                    st.caption(f"R$ {preco_sel:.2f}")

                key_item = f"{p_id}_{peso_sel}"
                qtd_atual = 0
                if key_item in st.session_state.custom_basket and isinstance(st.session_state.custom_basket[key_item], dict):
                    qtd_atual = st.session_state.custom_basket[key_item].get("qtd", 0)

                with col_stepper:
                    st.markdown("<div style='height: 6px;'></div>", unsafe_allow_html=True)
                    c_minus, c_val, c_plus = st.columns([1.0, 1.0, 1.0])

                    with c_minus:
                        if st.button("−", key=f"minus_{key_item}"):
                            nova_qtd = max(0, qtd_atual - 1)
                            if nova_qtd > 0:
                                st.session_state.custom_basket[key_item] = {
                                    "nome": f"{p_nome} ({peso_sel})",
                                    "qtd": nova_qtd,
                                    "preco_un": preco_sel
                                }
                            elif key_item in st.session_state.custom_basket:
                                del st.session_state.custom_basket[key_item]
                            st.rerun()

                    with c_val:
                        st.markdown(f"<div class='qtd-display'>{qtd_atual}</div>", unsafe_allow_html=True)

                    with c_plus:
                        if st.button("+", key=f"plus_{key_item}"):
                            nova_qtd = min(20, qtd_atual + 1)
                            st.session_state.custom_basket[key_item] = {
                                "nome": f"{p_nome} ({peso_sel})",
                                "qtd": nova_qtd,
                                "preco_un": preco_sel
                            }
                            st.rerun()

                st.markdown("<hr style='margin: 8px 0; border-top: 1px solid #f0f0f0;'>", unsafe_allow_html=True)

    total_itens = 0
    total_estimado = 0.0
    for v in st.session_state.custom_basket.values():
        if isinstance(v, dict) and "qtd" in v:
            total_itens += v["qtd"]
            total_estimado += v["qtd"] * v.get("preco_un", 0.0)

    st.markdown(f"**Total de pacotes/unidades:** `{total_itens}` — **Base:** `R$ {total_estimado:.2f}`")

    if total_itens > 0:
        if st.button("Ver Comparativo de Preços ➔"):
            st.session_state.step = "results"
            st.rerun()
    else:
        st.info("Toque em + em pelo menos 1 item para continuar.")

    if st.button("⬅️ Voltar"):
        st.session_state.step = "basket_selection"
        st.rerun()

# ==========================================
# TELA 4: RESULTADOS E COMPARAÇÃO DINÂMICA
# ==========================================
elif st.session_state.step == "results":
    st.markdown('<div class="main-title">Comparativo Dinâmico 📍</div>', unsafe_allow_html=True)

    base_lojas, dados_cep_atual, origem_coord = gerar_lojas_com_distancia_real(
        st.session_state.user_cep,
        st.session_state.search_radius
    )
    if dados_cep_atual:
        st.session_state.dados_endereco = dados_cep_atual

    end_info = st.session_state.dados_endereco or {}
    ref_local = f"{end_info.get('bairro', 'Região')} - {end_info.get('localidade', 'São Paulo')}" if end_info else st.session_state.user_cep

    sub_text = f"Lojas num raio de até <strong>{st.session_state.search_radius} km</strong> (Ref: {ref_local})"
    st.markdown(f'<div class="sub-title">{sub_text}</div>', unsafe_allow_html=True)
    st.caption(f"🎯 Ponto de cálculo: {origem_coord}")

    if st.session_state.basket_type == "oficial":
        with st.expander("📋 Ver 13 itens inclusos nesta Cesta Padrão (DIEESE)"):
            for item in ITENS_CESTA_OFICIAL:
                st.markdown(f"- {item}")
    else:
        with st.expander("📋 Ver produtos e pesos selecionados na sua Cesta Customizada"):
            for item_data in st.session_state.custom_basket.values():
                if isinstance(item_data, dict) and "nome" in item_data:
                    st.markdown(f"- {item_data['nome']} x {item_data['qtd']}")

    st.markdown("<br>", unsafe_allow_html=True)

    if st.session_state.basket_type == "custom":
        valor_base_custom = sum(
            item["preco_un"] * item["qtd"]
            for item in st.session_state.custom_basket.values()
            if isinstance(item, dict) and "preco_un" in item
        )

        for loja in base_lojas:
            loja["preco_exibido"] = valor_base_custom * loja["fator_custom"]
    else:
        for loja in base_lojas:
            loja["preco_exibido"] = loja["preco_cesta"]

    lojas_filtradas = sorted(base_lojas, key=lambda x: x["distancia_km"])

    if not lojas_filtradas:
        st.warning(f"⚠️ Nenhuma unidade encontrada neste raio de {st.session_state.search_radius} km. Tente aumentar o raio de busca.")
    else:
        vencedor = lojas_filtradas[0]
        demais_lojas = lojas_filtradas[1:]

        card_vencedor_html = (
            f'<div class="card-box" style="border: 2px solid #2E7D32; background-color: #F1F8E9;">'
            f'<span class="badge-orange" style="background-color: #C8E6C9; color: #1B5E20 !important;">🏆 Menor Preço Total</span>'
            f'<h3 style="margin: 5px 0; color: #1B5E20 !important;">🛒 {vencedor["nome"]}</h3>'
            f'<div class="address-text">📍 {vencedor["endereco"]} ({vencedor["distancia_km"]} km)</div>'
            f'<div class="price-tag" style="margin-bottom: 6px;">R$ {vencedor["preco_exibido"]:.2f}</div>'
            f'<div class="info-pagamento">💳🎫 Consulte formas de pagamento com a rede ({vencedor["nome"]}).</div>'
            f'</div>'
        )
        st.markdown(card_vencedor_html, unsafe_allow_html=True)

        if demais_lojas:
            st.markdown("---")
            st.markdown("#### Demais Opções Disponíveis na Região:")

            for loja in demais_lojas:
                card_loja_html = (
                    f'<div class="card-box">'
                    f'<strong style="color: #1E1E1E !important;">🛒 {loja["nome"]}</strong><br>'
                    f'<div class="address-text">📍 {loja["endereco"]} ({loja["distancia_km"]} km)</div>'
                    f'<span style="color: #C62828 !important; font-weight: bold; font-size: 1.05rem;">R$ {loja["preco_exibido"]:.2f}</span><br>'
                    f'<div class="info-pagamento">💳🎫 Consulte formas de pagamento com a rede ({loja["nome"]}).</div>'
                    f'</div>'
                )
                st.markdown(card_loja_html, unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)

    col_btn1, col_btn2 = st.columns(2)

    with col_btn1:
        if st.button("📍 Alterar CEP/Raio"):
            st.session_state.step = "location_setup"
            st.rerun()

    with col_btn2:
        texto_botao = "✏️ Alterar Itens" if st.session_state.basket_type == "custom" else "🛒 Mudar Cesta"
        if st.button(texto_botao):
            if st.session_state.basket_type == "custom":
                st.session_state.step = "custom_builder"
            else:
                st.session_state.step = "basket_selection"
            st.rerun()
