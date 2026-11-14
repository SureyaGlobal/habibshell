import requests
from bs4 import BeautifulSoup

def get_price(url):
    headers = {'User-Agent': 'Mozilla/5.0'}
    response = requests.get(url, headers=headers)
    soup = BeautifulSoup(response.text, 'html.parser')
    # የዋጋ መለያውን እዚህ ያስገቡ
    price = soup.find('span', {'class': 'price'}).text
    return price
def check_profitability(current_price, target_price):
    # ዋጋው ከታለመው በታች መሆኑን ያረጋግጣል
    if current_price <= target_price:
        return True
    return False
        if check_profitability(current_price, target_price):
            print(f"ማሳሰቢያ፡ {current_price} ዋጋው አዋጪ ነው! ለሻጩ መልእክት ይላክ።")
