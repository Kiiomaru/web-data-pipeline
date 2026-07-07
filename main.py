from playwright.sync_api import sync_playwright
from scrappers.bookstocrape import Bookstocrape
from scrappers.gutenberg import Gutemberg
from services.utils import abrir_navegador, carregar_dados, fechar_navegador


def app():
    df_produtos = carregar_dados("Produtos.xlsx")
    df_produtos["link"] = df_produtos["link"].astype(object)
    df_produtos["preco"] = df_produtos["preco"].astype(object)
    gutenberg = Gutemberg()
    bookstocrape = Bookstocrape()

    with sync_playwright() as pw:
        pagina, navegador = abrir_navegador(pw)
        for linha in df_produtos.index:
            nome = df_produtos.loc[linha, "nome"]
            print(f"\n===== Livro: {nome} =====")
            autor = df_produtos.loc[linha, "autor"]
            categoria = df_produtos.loc[linha, "categoria"]
            lista_resultados = gutenberg.pesquisar_livros(pagina, nome)
            link1, preco1 = gutenberg.tratar_lista(lista_resultados, nome, autor)
            print(nome, link1, preco1)
            if not link1:
                bookstocrape.pesquisar_livros(pagina, categoria)
                link2, preco2 = bookstocrape.tratar_lista(pagina, nome)
                print(nome, link2, preco2)

                df_produtos.loc[linha, "preco"] = preco2
                df_produtos.loc[linha, "link"] = link2
            else:
                df_produtos.loc[linha, "preco"] = preco1
                df_produtos.loc[linha, "link"] = link1
        fechar_navegador(navegador)
        df_produtos.to_excel("ProdutosAtualizados.xlsx", index=False)


if __name__ == "__main__":
    app()
