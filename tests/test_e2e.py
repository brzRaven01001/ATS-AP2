from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

def test_compra_e2e():
    options = webdriver.ChromeOptions()
    options.add_argument('--headless')
    options.add_argument('--no-sandbox')
    options.add_argument('--disable-dev-shm-usage')
    
    driver = webdriver.Chrome(options=options)
    
    try:
        driver.get("http://localhost:5000/")
        
        wait = WebDriverWait(driver, 10)
        botao_compra = wait.until(EC.element_to_be_clickable((By.ID, 'comprar')))
        botao_compra.click()
        
        mensagem = wait.until(EC.text_to_be_present_in_element((By.ID, 'mensagem_sucesso'), "Sucesso"))
        assert mensagem is True
    finally:
        driver.quit()