import pandas as pd


def carregar_dados(dados):
    dataframe = pd.read_excel(dados)
    return dataframe


def abrir_navegador(pw):
    navegador = pw.chromium.launch(headless=False, slow_mo=800)
    contexto = navegador.new_context()
    pagina = contexto.new_page()
    return pagina, navegador


def fechar_navegador(navegador):
    navegador.close()
