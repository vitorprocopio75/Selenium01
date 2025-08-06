from selenium import webdriver
from selenium.webdriver.common.by import By

# Abrir navegador
navegador = webdriver.Chrome()
navegador.get("https://quotes.toscrape.com")

# Encontrar as frases (quotes)
quotes = navegador.find_elements(By.CLASS_NAME, "quote")

# Imprimir as 10 frases da primeira página
for i, quote in enumerate(quotes[:10]):
    texto = quote.find_element(By.CLASS_NAME, "text").text
    autor = quote.find_element(By.CLASS_NAME, "author").text
    tags = [tag.text for tag in quote.find_elements(By.CLASS_NAME, "tag")]

    print(f"\n{i+1}. {texto}")
    print(f"   por {autor}")
    print(f"   Tags: {', '.join(tags)}\n")

navegador.quit()
