import argparse
from bs4 import BeautifulSoup
import requests


def get_price(url):
  headers = {'User-Agent': 'Mozilla/5.0'}
  response = requests.get(url, headers=headers)
  soup = BeautifulSoup(response.text, 'html.parser')
  # የዋጋ መለያውን እዚህ ያስገቡ
  price_element = soup.find('span', {'class': 'price'})
  return float(price_element.text) if price_element else 0.0


def check_profitability(current_price, target_price):  return current_price <= target_price


if __name__ == '__main__':
  parser = argparse.ArgumentParser(description='የዋጋ መከታተያ ቦት')
  parser.add_argument(
      '--url', required=True, help='የሚፈልጉት የዌብሳይት ሊንክ'
  )
  parser.add_argument(
      '--target', type=float, required=True, help='የእርስዎ የታለመው ዋጋ'
  )
  args = parser.parse_args()

  current_price = get_price(args.url)
  if check_profitability(current_price, args.target):
    print(
        f'ማሳሰቢያ፡ {current_price} ዋጋው አዋጪ ነው! ለሻጩ መልእክት ይላክ።'
    )
  else:
    print(f'አሁን ያለው ዋጋ {current_price} ገደቡን አልፏል።')
