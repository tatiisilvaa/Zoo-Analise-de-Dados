import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go

# --- CONFIGURAÇÃO DA PÁGINA ---
st.set_page_config(
    page_title="Portal de Gestão | Dashboard",
    page_icon="🌿",
    layout="wide",
    initial_sidebar_state="expanded",
)

# --- ESTILO CSS PERSONALIZADO (Minimalismo + Cores: Verde, Branco, Amarelo) ---
st.markdown(f"""
    <style>
    /* Fundo e Texto */
    .stApp {{
        background-color: #FFFFFF;
        color: #1E1E1E;
    }}
    
    /* Sidebar */
    [data-testid="stSidebar"] {{
        background-color: #F1F8E9; /* Verde bem claro */
        border-right: 1px solid #C8E6C9;
    }}
    
    /* Cartões de KPI */
    div[data-testid="stMetric"] {{
        background-color: #FFFFFF;
        border: 1px solid #E0E0E0;
        padding: 20px;
        border-radius: 12px;
        box-shadow: 0 4px 6px rgba(0,0,0,0.02);
        border-top: 5px solid #2E7D32; /* Topo Verde */
    }}

    /* Botões e Inputs */
    .stSelectbox label {{ color: #2E7D32 !important; font-weight: bold; }}
    
    /* Customização de Títulos */
    h1, h2, h3 {{
        color: #1B5E20; /* Verde Escuro */
        font-family: 'Helvetica Neue', sans-serif;
    }}
    
    /* Esconder menus desnecessários do Streamlit */
    #MainMenu {{visibility: hidden;}}
    footer {{visibility: hidden;}}
    </style>
    """, unsafe_allow_html=True)

# --- CARREGAMENTO DE DADOS (Simulado a partir dos seus arquivos) ---
@st.cache_data
def load_data():
    # Setores e Orçamentos
    df_setores = pd.DataFrame([
        {"Setor": "TI", "Orcamento": 80000, "Custo_Infra": 15000, "Meta": 0},
        {"Setor": "Vendas", "Orcamento": 50000, "Custo_Infra": 7000, "Meta": 200000},
        {"Setor": "Operações", "Orcamento": 95000, "Custo_Infra": 25000, "Meta": 0},
        {"Setor": "Atendimento", "Orcamento": 35000, "Custo_Infra": 4500, "Meta": 0},
        {"Setor": "RH", "Orcamento": 25000, "Custo_Infra": 3000, "Meta": 0},
        {"Setor": "Diretoria", "Orcamento": 120000, "Custo_Infra": 10000, "Meta": 0}
    ])
    
    # Funcionários
    df_func = pd.DataFrame({
        'Setor': ['Operações','Vendas','TI','Atendimento','Operações','TI','Vendas','RH','Atendimento','Operações','Diretoria','TI','Vendas','Atendimento','Operações'],
        'Salario': [3500, 8500, 5500, 2500, 6200, 9200, 3000, 4800, 2500, 4500, 15000, 3200, 3000, 5500, 2200],
        'Horas_Extras': [12, 0, 8, 25, 5, 10, 15, 0, 18, 4, 0, 22, 10, 8, 30]
    })
    
    # Vendas e Feedback
    df_vendas = pd.DataFrame({
        'Valor': [1540.5, 320, 8900, 450.75, 2100, 650, 120, 800, 12500, 430, 3400, 950.25, 200, 5600, 800],
        'Nota': [5, 2, 4, 5, 5, 3, 1, 4, 5, 2, 5, 4, 5, 3, 5]
    })
    
    return df_setores, df_func, df_vendas

df_setores, df_func, df_vendas = load_data()

# --- SIDEBAR (FILTROS) ---
with st.sidebar:
    st.image("https://cdn-icons-png.flaticon.com/512/1998/1998087.png", width=80) # Ícone folha verde
    st.title("Filtros")
    setor_selecionado = st.selectbox("Selecione o Setor para análise:", ["Geral"] + list(df_setores['Setor'].unique()))
    st.markdown("---")
    st.markdown("### 💡 Status do Sistema")
    st.success("Dados atualizados")
    st.warning("Meta mensal em risco")

# --- LÓGICA DE FILTRAGEM ---
if setor_selecionado == "Geral":
    faturamento = df_vendas['Valor'].sum()
    meta = df_setores['Meta'].sum()
    horas_ext = df_func['Horas_Extras'].sum()
    satisfacao = df_vendas['Nota'].mean()
else:
    # Simulação proporcional para o setor selecionado
    faturamento = df_vendas['Valor'].sum() if setor_selecionado == "Vendas" else 0
    meta = df_setores[df_setores['Setor'] == setor_selecionado]['Meta'].values[0]
    horas_ext = df_func[df_func['Setor'] == setor_selecionado]['Horas_Extras'].sum()
    satisfacao = 4.2 # Média simulada por setor

# --- CABEÇALHO ---
st.title("🌿 Performance Corporativa")
st.markdown(f"Exibindo dados de: **{setor_selecionado}** | Competência: **Abril 2024**")

# --- DASHBOARD LAYOUT ---
# Linha 1: KPIs
m1, m2, m3, m4 = st.columns(4)
m1.metric("Faturamento", f"R$ {faturamento:,.2f}")
m2.metric("Meta Mensal", f"R$ {meta:,.2f}")
m3.metric("Satisfação Cliente", f"{satisfacao:.1f} / 5.0")
m4.metric("Horas Extras", f"{horas_ext}h")

st.markdown("---")

# Linha 2: Gráficos
col_left, col_right = st.columns([1.5, 1])

with col_left:
    st.subheader("Progresso em relação à Meta")
    # Gráfico de Indicador (Gauge)
    fig_gauge = go.Figure(go.Indicator(
        mode = "gauge+number",
        value = faturamento,
        domain = {'x': [0, 1], 'y': [0, 1]},
        title = {'text': "Faturamento Total", 'font': {'size': 18}},
        gauge = {
            'axis': {'range': [None, meta if meta > 0 else 50000]},
            'bar': {'color': "#FBC02D"}, # Amarelo
            'bgcolor': "white",
            'borderwidth': 2,
            'bordercolor': "#2E7D32", # Verde
            'steps': [
                {'range': [0, meta*0.5], 'color': '#F1F8E9'},
                {'range': [meta*0.5, meta], 'color': '#DCEDC8'}]
        }
    ))
    fig_gauge.update_layout(height=350, margin=dict(t=50, b=20))
    st.plotly_chart(fig_gauge, use_container_width=True)

with col_right:
    st.subheader("Distribuição de Custos")
    # Gráfico de Rosca minimalista
    fig_pizza = px.pie(
        df_setores, values='Orcamento', names='Setor', 
        hole=0.7,
        color_discrete_sequence=['#1B5E20', '#2E7D32', '#4CAF50', '#81C784', '#C8E6C9', '#FBC02D']
    )
    fig_pizza.update_layout(showlegend=False, height=350, margin=dict(t=30, b=10, l=10, r=10))
    st.plotly_chart(fig_pizza, use_container_width=True)

# Linha 3: Tabela de Detalhes
with st.expander("📄 Visualizar Relatório Detalhado"):
    st.table(df_setores.style.format({'Orcamento': 'R$ {:.2f}', 'Meta': 'R$ {:.2f}'}))

# RODAPÉ
st.markdown(
    """
    <div style="text-align: center; color: #9E9E9E; padding: 20px;">
        Plataforma desenvolvida para análise estratégica de faturamento e custos v1.0
    </div>
    """, unsafe_allow_html=True
)
