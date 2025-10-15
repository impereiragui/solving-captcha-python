import traceback, os
from selenium import webdriver
from selenium.webdriver.common.by import By
from anticaptchaofficial.recaptchav3proxyless import *

driver = webdriver.Chrome()
url = 'https://portalapp-br.avla.com/'


def captcha_process():
    
    API_KEY = os.getenv('API_KEY')
    SITE_KEY = "6LdGZFUaAAAAAKa0qTE3Fa4If4h2hFnZYujG-OyX"

    solver = recaptchaV3Proxyless()
    solver.set_verbose(1)
    solver.set_key(API_KEY)
    solver.set_website_url(url)
    solver.set_website_key(SITE_KEY)
    solver.set_page_action("login")
    solver.set_min_score(0.9)

    # Specify softId to earn 10% commission with your app.
    # Get your softId here: https://anti-captcha.com/clients/tools/devcenter
    solver.set_soft_id(0)

    g_response = solver.solve_and_return_solution()
    if g_response != 0:
        print("g-response: "+g_response)
        return g_response
    else:
        print("task finished with error "+solver.error_code)
        raise Exception("Solve captcha error: "+solver.error_code)

def inject_token_before_submit(driver, token):
    
    driver.execute_script(f"""
        (function() {{
            let el = document.querySelector('[name="g-recaptcha-response"]');
            if(!el){{
                el = document.createElement('textarea');
                el.name = 'g-recaptcha-response';
                el.style.display = 'none';
                document.body.appendChild(el);
            }}
            el.value = '{token}';
            el.dispatchEvent(new Event('input', {{bubbles: true}}));
            el.dispatchEvent(new Event('change', {{bubbles: true}}));
        }})();
    """)
    

def login():
    token = captcha_process()

    driver.get(url)

    inject_token_before_submit(driver, token)
    
    driver.find_element(By.ID, 'organizationalUnit').click()
    cnpj_focus = driver.find_element(By.XPATH, "//input[@id = 'organizationalUnit' and contains(@class, 'on-focus')]")
    cnpj_focus.send_keys("123")
    
    driver.find_element(By.ID, 'username').click()
    username_focus = driver.find_element(By.XPATH, "//input[@id = 'username' and contains(@class, 'on-focus')]")
    username_focus.send_keys("123")

    driver.find_element(By.ID, 'password').click()
    senha_focus = driver.find_element(By.XPATH, "//input[@id = 'password' and contains(@class, 'on-focus')]")
    senha_focus.send_keys("123")
    
    driver.find_element(By.CSS_SELECTOR, '.btn.primary').click()

    invalid_pass = driver.find_elements(By.CSS_SELECTOR, ".avla-input-error__text.small-text")
    if invalid_pass:
        raise Warning("Login failed.")


try:
    login()
    
except Exception as err:
    traceback.print_exc()

finally:
    if driver:
        driver.close()