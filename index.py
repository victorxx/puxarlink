from playwright.sync_api import sync_playwright
import time
import os

try:
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        page = browser.new_page()
        links = []

        # Acessa a página de vídeos
        page.goto('https://www.youtube.com/@JrDubl%C3%AA/videos', timeout=500000)
        page.wait_for_load_state('networkidle', timeout=50000)

        # Rola a página para carregar mais vídeos (5 vezes)
        for _ in range(9):
            page.mouse.wheel(0, 10000000000)
            time.sleep(2)

        # Captura os links dos vídeos
        videos = page.locator('a#video-title-link')
        contagem = videos.count()

        for y in range(contagem):
            video = videos.nth(y).get_attribute('href')
            if video and "watch?v=" in video:
                video_id = video.split('watch?v=')[1]
                embed_link = f"https://www.youtube.com/embed/{video_id}"
                transforma=f'"{embed_link}"'
                links.append(transforma)

        # Prepara os links para salvar
        final = ',\n'.join(links)
        print('Os links vão ser gravados em um arquivo de texto...')

        # Caminho do arquivo (você pode alterar)
        bloco = r'C:\Users\vitor\Desktop\imagenslinks.txt'
        with open(bloco, 'a+', encoding='utf-8') as file:
            file.write(final + '\n')

        print('Gravado no bloco de notas com sucesso.')

except Exception as e:
    print('Ocorreu um erro:', e)
