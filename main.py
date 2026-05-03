from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions
from fake_useragent import UserAgent
import time

options = Options()
options.add_experimental_option('useAutomationExtension', False)
options.add_experimental_option('excludeSwitches', ['enable-automation'])
options.add_experimental_option(
    'prefs', {'profile.managed_default_content_settings.media_stream': 2}
)
options.add_argument('--start-maximized')
options.add_argument('--disable-infobars')
#options.add_argument('--disable-extensions')
options.add_argument('--disable-dev-shm-usage')
options.add_argument('--no-sandbox')
options.add_argument('--window-size=1920,1200')
options.add_argument('--start-fullscreen')
options.add_argument('--mute-audio')
options.add_extension('./ublock.crx')
options.add_argument('--blink-settings=imagesEnabled=false')
options.add_argument('--disable-notifications')
options.add_argument(
    '--disable-features=PreloadMediaEngagementData,MediaEngagementBypassAutoplayPolicies'
)
options.add_argument('--autoplay-policy=user-required')
ua = UserAgent()
user_agent = ua.random
options.add_argument(f"user-agent={user_agent}")

monpilote = webdriver.Chrome(options=options)
print('Chrome démarré')

monpilote.get('https://diioriomonaco.mc/')

monboutonProduits = WebDriverWait(monpilote, timeout=10).until(expected_conditions.element_to_be_clickable((By.XPATH,'//a[contains(text(),"Souliers")]')))
monboutonProduits.click()

listChaussures = WebDriverWait(monpilote, timeout=3).until(expected_conditions.presence_of_all_elements_located ((By.XPATH, '//a[contains(@href,"products")]')))
nom = "Di iorio Monaco"
a = []

a.append(['Chaussure', 'Prix'])
for x in listChaussures:
    chaussures = x.text
    prix = ""

    try:
        prix = x.find_element(By.XPATH, '../..//span[contains(text(),"€")]').text
    except:
        prix = ""
    
    print(chaussures, prix)
    if chaussures != "" : 
        r = [chaussures, prix ]
        a.append( r )

print(a)

import csv
fichier = open( "chaussures.csv" , "w" )
écrivain = csv.writer( fichier , delimiter="," )
écrivain.writerows( a  )
fichier.close()

input("Presser une touche pour quitter...")