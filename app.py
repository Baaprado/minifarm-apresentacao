import streamlit as st

st.set_page_config(
    page_title="Mini Farm | Gestão Comercial",
    page_icon="📊",
    layout="centered",
)

st.title("Mini Farm — Gestão Comercial")
st.caption("Projeto interno em desenvolvimento")

st.markdown(
    """
    Aplicação de apoio à gestão da Mini Farm, loja de brinquedos
    e colecionáveis, voltada ao acompanhamento de vendas, anúncios
    e estoque no Mercado Livre.

    ### Funcionalidades previstas

    - Monitoramento de vendas por produto.
    - Controle do estoque próprio e Full.
    - Histórico de movimentações.
    - Indicadores e alertas de necessidade de reposição.

    ### Segurança e governança

    - Integração prevista pela API oficial do Mercado Livre,
      exclusivamente com permissões de leitura.
    - Nenhuma alteração de anúncios, preços, pedidos ou estoques
      no Mercado Livre.
    - Acesso restrito às informações operacionais, com minimização
      de dados e proteção das credenciais.
    """
)

st.info(
    "Esta página é exclusivamente institucional. Não está conectada "
    "à loja e não exibe dados de vendas, estoque ou clientes."
)
