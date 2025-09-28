from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
import time

def executar_automacao(url):
    chrome_options = Options()
    chrome_options.add_argument("--headless")
    chrome_options.add_argument("--no-sandbox")
    chrome_options.add_argument("--disable-dev-shm-usage")

    driver = webdriver.Chrome(options=chrome_options)

    try:
        driver.get(url)
        time.sleep(3)

        titulo = driver.title
        try:
            primeiro_h1 = driver.find_element(By.TAG_NAME, "h1").text
        except:
            primeiro_h1 = None

        return {
            "sucesso": True,
            "titulo": titulo,
            "h1": primeiro_h1,
            "url": url,
            "mensagem": "Automação concluída com sucesso!"
        }
    except Exception as e:
        return {
            "sucesso": False,
            "erro": str(e),
            "mensagem": "Erro durante a automação."
        }
    finally:
        driver.quit()
