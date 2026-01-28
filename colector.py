import asyncio
from playwright.async_api import async_playwright
import json
from datetime import datetime

# Configurações de cada site (A "anatomia" de cada portal)
CONFIG = {
    "ge.globo.com": {
        "links": ".feed-post-link",
        "dominio": "https://ge.globo.com"
    },
    "uol.com.br": {
        "links": ".thumb-caption h3, .thumbnails-wrapper a, .thumb-title",
        "dominio": "https://www.uol.com.br"
    },
    "espn.com.br": {
        "links": ".contentItem__title",
        "dominio": "https://www.espn.com.br"
    }
}

def save_database(database):
    with open("noticias_mercado.json", "w", encoding="utf-8") as f:
        json.dump(database, f, ensure_ascii=False, indent=4)

async def run():
    database = []
    
    async with async_playwright() as p:
        # Lançamos o browser com User-Agent para parecer um navegador real
        browser = await p.chromium.launch(headless=False)
        context = await browser.new_context(
            user_agent="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/122.0.0.0 Safari/537.36"
        )
        page = await context.new_page()

        links_principais = [
            "https://ge.globo.com/futebol/central-do-mercado/", 
            "https://www.uol.com.br/esporte/futebol/ultimas/", 
            "https://www.espn.com.br/futebol/"
        ]

        for site_url in links_principais:
            print(f"\n🌐 Portal: {site_url}")
            domain_key = "ge.globo.com" if "globo" in site_url else "uol.com.br" if "uol" in site_url else "espn.com.br"
            conf = CONFIG[domain_key]

            try:
                await page.goto(site_url, wait_until="domcontentloaded", timeout=60000)
                await page.wait_for_selector(conf["links"], timeout=15000)
                
                posts = await page.locator(conf["links"]).all()
                print(f"✅ Encontradas {len(posts)} notícias!")

                materia_links = []
                for post in posts[:5]: # Top 5 de cada fonte
                    titulo = await post.inner_text()
                    href = await post.get_attribute("href") or await post.locator("xpath=..").get_attribute("href")
                    
                    if href and titulo:
                        full_link = href if href.startswith("http") else conf["dominio"] + href
                        materia_links.append({"titulo": titulo.strip(), "url": full_link})

                # Loop para ler cada matéria
                for item in materia_links:
                    print(f"🔎 Lendo: {item['titulo'][:50]}...")
                    try:
                        await page.goto(item['url'], wait_until="domcontentloaded", timeout=40000)
                        
                        # Rola a página para "acordar" o conteúdo dinâmico
                        await page.evaluate("window.scrollTo(0, document.body.scrollHeight / 4)")
                        await asyncio.sleep(2)

                        # SELETOR MESTRE: Busca parágrafos dentro de containers de notícia conhecidos
                        # Usamos state="attached" para não travar em elementos ocultos (hidden)
                        content_selector = "article p, .c-news__body p, .text p, .body-container p, .content-text__container p, .article-body p"
                        
                        try:
                            await page.wait_for_selector(content_selector, state="attached", timeout=15000)
                            paragraphs = await page.locator(content_selector).all_inner_texts()
                            
                            # Filtro: Remove frases curtas (anúncios, legendas) e limpa espaços
                            cleaned_paragraphs = [p.strip() for p in paragraphs if len(p.strip()) > 60]
                            full_text = "\n".join(cleaned_paragraphs)

                            if len(full_text) > 200:
                                database.append({
                                    "title": item['titulo'],
                                    "url": item['url'],
                                    "content": full_text,
                                    "source": domain_key,
                                    "collected_at": datetime.now().isoformat()
                                })
                                save_database(database)
                                print(f"   💾 Salvo! ({len(full_text)} caracteres)")
                            else:
                                print("   ⚠️ Conteúdo insuficiente encontrado.")

                        except Exception:
                            print("   ❌ Não foi possível localizar o corpo do texto.")
                        
                    except Exception as e:
                        print(f"   ⚠️ Erro ao acessar matéria: {e}")

            except Exception as e:
                print(f"❌ Erro ao listar notícias: {e}")

        await browser.close()
        print(f"\n🏁 Coleta finalizada! Total: {len(database)} notícias.")

if __name__ == "__main__":
    asyncio.run(run())