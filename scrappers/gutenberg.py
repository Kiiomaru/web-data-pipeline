from urllib.parse import urljoin
from playwright.sync_api import TimeoutError


class Gutemberg:
    def pesquisar_livros(self, pagina, nome):
        pagina.goto("https://www.gutenberg.org/")
        pagina.get_by_role("textbox", name="Search books").fill(nome)
        pagina.get_by_role("textbox", name="Search books").press("Enter")
        try:
            pagina.locator(".booklink").first.wait_for(timeout=5000)
        except TimeoutError:
            return []
        lista_resultados = pagina.locator(".booklink").all()
        return lista_resultados

    def tratar_lista(self, lista_resultados, nome, autor):
        if not lista_resultados:
            return None, None
        preco = None
        link = None
        for resultado in lista_resultados:
            texto = resultado.inner_text().lower()
            titulo = nome.lower() in texto
            autor_normalizado = str(autor).lower()
            autor = any(
                palavra in texto
                for palavra in str(autor_normalizado).split()
                if len(palavra) > 2
            )

            if titulo and autor:
                href = resultado.locator(".link").get_attribute("href")
                link = urljoin("https://www.gutenberg.org/", href)

                break

        if link:
            preco = 0

        return link, preco
