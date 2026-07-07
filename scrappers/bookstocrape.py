from urllib.parse import urljoin


class Bookstocrape:
    def pesquisar_livros(self, pagina, categoria):
        pagina.goto("https://books.toscrape.com")
        try:
            pagina.locator(".nav.nav-list").get_by_role(
                "link", name=categoria, exact=True
            ).click()
            pagina.wait_for_load_state("networkidle", timeout=5000)
        except Exception as e:
            print(f"Não foi possivel localizar categoria, erro: {e}")

    def tratar_lista(self, pagina, nome):
        link = None
        preco = None
        while True:
            pagina.locator(".product_pod").first.wait_for(state="visible", timeout=5000)
            lista_resultados = pagina.locator(".product_pod").all()
            for resultado in lista_resultados:
                elemento = resultado.locator("h3 a")
                titulo = elemento.get_attribute("title")

                if nome.lower() in titulo.lower():
                    href = elemento.get_attribute("href")
                    link = urljoin("https://books.toscrape.com", href)
                    preco = resultado.locator(".price_color").inner_text()
                    return link, preco

            try:
                botao_next = pagina.get_by_role("link", name="next", exact=True)
                if botao_next.is_visible():
                    botao_next.click()

                pagina.wait_for_load_state("networkidle", timeout=5000)

            except Exception:
                break
        return link, preco
