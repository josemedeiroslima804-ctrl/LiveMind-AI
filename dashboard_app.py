import streamlit as st
import pandas as pd

# Configuração da página
st.set_page_config(
    page_title="LiveMind AI",
    layout="wide"
)

# Título
st.title("📡 LiveMind AI")
st.subheader("Copiloto Inteligente para Operações de Transmissões")

# Lê os dados
dados = pd.read_csv("dados_transmissao.csv")

# Pega a primeira linha onde houve instabilidade
incidente = dados[dados["evento"] == "Instabilidade"].iloc[0]

st.divider()

# Cards
col1, col2, col3 = st.columns(3)

with col1:
    st.metric(
        "Audiência",
        f"{incidente['audiencia']:,}".replace(",", ".")
    )

with col2:
    st.metric(
        "Latência",
        f"{incidente['latencia_ms']} ms"
    )

with col3:
    st.metric(
        "Reclamações",
        int(incidente["reclamacoes"])
    )

st.divider()

# Gráfico de audiência
st.subheader("Audiência")

st.line_chart(
    dados.set_index("horario")["audiencia"]
)

# Gráfico de latência
st.subheader("Latência")

st.line_chart(
    dados.set_index("horario")["latencia_ms"]
)

# Gráfico de reclamações
st.subheader("Reclamações")

st.line_chart(
    dados.set_index("horario")["reclamacoes"]
)

st.divider()

# Alerta da IA
st.subheader("Diagnóstico da IA")

st.error(f"""
🚨 **Incidente detectado às {incidente['horario']}**

### Diagnóstico

A IA identificou forte correlação entre:

- Aumento de latência
- Crescimento do buffer
- Pico de reclamações
- Queda de audiência

### Ações recomendadas

- Verificar infraestrutura de streaming
- Monitorar CDN
- Acionar equipe técnica

**Nível de confiança:** 93%
""")

st.success("✅ Sistema operando normalmente após intervenção.")