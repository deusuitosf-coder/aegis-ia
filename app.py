import streamlit as st
from groq import Groq
from fpdf import FPDF

st.set_page_config(page_title="Aegis", page_icon="🛡️", layout="wide")
st.markdown('<h1 style="text-align:center; color:#1E3A8A;">🛡️ AEGIS</h1>', unsafe_allow_html=True)
st.markdown('<p style="text-align:center; color:#10B981;">Conformidade EU AI Act Automática</p>', unsafe_allow_html=True)

key = st.sidebar.text_input("Groq API Key", type="password")
model_name = None
client = None

if key:
    try:
        client = Groq(api_key=key, timeout=30.0)
        all_models = client.models.list()
        chosen_model = None
        for m in all_models.data:
            mid = m.id.lower()
            if ("qwen" in mid or "gpt-oss" in mid or "llama" in mid or "gemma" in mid) and "whisper" not in mid and "orpheus" not in mid and "safety" not in mid and "guard" not in mid:
                chosen_model = m.id
                break
        model_name = chosen_model
        if model_name:
            st.sidebar.success(f"IA Conectada: {model_name}")
        else:
            st.sidebar.error("Nenhum modelo compatível encontrado.")
    except Exception as e:
        st.sidebar.error(f"Erro: {e}")

aba = st.sidebar.radio("Menu", ["🏠 Sobre", "🔍 Classificador", "📄 Gerador PDF", "📞 Contato & FAQ"])

if aba == "🏠 Sobre":
    st.header("O que é o AEGIS?")
    st.markdown("### 🛡️ Seu Assistente de Conformidade Legal para IA\n\nO **AEGIS** é uma plataforma inteligente que ajuda empresas a cumprir o **EU AI Act**.\n\n### 🎯 Funcionalidades:\n- Classificação de risco\n- Geração de Dossiês Técnicos (PDF)\n- Explicação de obrigações legais")

elif aba == "🔍 Classificador":
    st.header("Classificação de Risco - EU AI Act")
    txt = st.text_area("Descreva o sistema de IA:", height=150)
    if st.button("Analisar Risco", type="primary"):
        if key and model_name:
            with st.spinner('Analisando...'):
                response = client.chat.completions.create(messages=[{"role": "user", "content": f"Você é especialista em EU AI Act. Classifique o risco deste sistema e liste as obrigações: {txt}"}], model=model_name)
                st.markdown(response.choices[0].message.content)
        else:
            st.warning("Insira a chave API na barra lateral.")

elif aba == "📄 Gerador PDF":
    st.header("Gerador de Dossiê Técnico (Anexo IV)")
    nome = st.text_input("Nome do Sistema", placeholder="Ex: Sistema_Bancario")
    dados = st.text_area("Dados Técnicos:", height=200)
    if st.button("Gerar PDF", type="primary"):
        if key and model_name:
            with st.spinner('Gerando documento...'):
                response = client.chat.completions.create(messages=[{"role": "user", "content": f"Crie um Dossiê Técnico formal (Anexo IV do EU AI Act) para: {dados}"}], model=model_name)
                ai_text = response.choices[0].message.content
                pdf = FPDF()
                pdf.add_page()
                pdf.set_font("Arial", "B", 16)
                pdf.cell(0, 10, f"Dossiê Técnico - {nome}", 0, 1, "C")
                pdf.ln(5)
                pdf.set_font("Arial", size=11)
                pdf.multi_cell(0, 8, txt=ai_text.encode('latin-1', 'replace').decode('latin-1'))
                filename = f"Aegis_{nome}.pdf"
                pdf.output(filename)
                st.success(f"PDF '{filename}' gerado!")
                with open(filename, "rb") as f:
                    st.download_button("Baixar PDF", data=f, file_name=filename, mime="application/pdf")
        else:
            st.warning("Insira a chave API na barra lateral.")

elif aba == "📞 Contato & FAQ":
    st.header("Fale Conosco")
    st.markdown("### 📧 Emails de Contato\n\n| Departamento | Email |\n|---|---|\n| **Suporte** | suporte@aegis-ia.com |\n| **Comercial** | comercial@aegis-ia.com |\n\n---\n### ❓ Perguntas Frequentes")
    with st.expander("O que é o EU AI Act?"):
        st.write("É a lei europeia que regula o uso de inteligência artificial.")
    with st.expander("O AEGIS substitui um advogado?"):
        st.write("Não. É uma ferramenta de apoio para agilizar a conformidade.")
