import streamlit as st
import pandas as pd
import os
from datetime import datetime

# Configuração da página
st.set_page_config(page_title="Controle de Laboratório", layout="centered")

ARQUIVO_DB = "historico_retirada.csv"

# Criar o arquivo se não existir
if not os.path.exists(ARQUIVO_DB):
    df_init = pd.DataFrame(columns=["Data", "OS", "Modelo", "Base", "USB", "Fone", "Assinatura"])
    df_init.to_csv(ARQUIVO_DB, index=False)

st.title("💻 Retirada de Aparelhos LAB MX")

with st.form("formulario_retirada", clear_on_submit=True):
    col1, col2 = st.columns(2)
    with col1:
        data = st.date_input("Data da Retirada", datetime.now())
        os_num = st.text_input("Ordem de Serviço (OS)")
        modelo = st.text_input("Modelo do Aparelho")
    with col2:
        st.write("**Acessórios:**")
        base = st.checkbox("Possui Base?")
        usb = st.checkbox("Possui USB?")
        fone = st.checkbox("Possui Fone?")
    assinatura = st.text_input("Assinatura (Nome de quem retira)")
    botao_salvar = st.form_submit_button("Registrar Retirada")

if botao_salvar:
    if os_num and modelo and assinatura:
        novo_registro = {
            "Data": data.strftime("%d/%m/%Y"), "OS": os_num, "Modelo": modelo,
            "Base": "Sim" if base else "Não", "USB": "Sim" if usb else "Não",
            "Fone": "Sim" if fone else "Não", "Assinatura": assinatura
        }
        df = pd.read_csv(ARQUIVO_DB)
        df = pd.concat([df, pd.DataFrame([novo_registro])], ignore_index=True)
        df.to_csv(ARQUIVO_DB, index=False)
        st.success("✅ Registro salvo com sucesso!")

st.divider()
st.subheader("📋 Histórico")
if os.path.exists(ARQUIVO_DB):
    dados = pd.read_csv(ARQUIVO_DB)
    st.dataframe(dados, use_container_width=True)