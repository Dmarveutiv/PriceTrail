from bs4 import BeautifulSoup
import requests
import time
import csv

def find_sony_headsets():
   html_text = requests.get('https://jiji.ng/headphones?filter_attr_1521_brand=Sony').text
   soup = BeautifulSoup(html_text, 'lxml')
   adverts = soup.find_all('div', class_ = 'b-list-advert-base__data b-list-advert-base__data--one-image')
   with open('adverts/sony_headphones.csv', 'w', newline='', encoding='utf-8-sig') as f:
      writer = csv.writer(f)
      writer.writerow(['No.', 'Title', 'Price'])
      for index, advert in enumerate(adverts, start = 1):
         advert_title = advert.find('div', class_ = 'b-advert-title-inner qa-advert-title b-advert-title-inner--div').text
         advert_price = advert.find('div', class_ = 'qa-advert-price').text
         writer.writerow([index, advert_title, advert_price])
if __name__ == '__main__':
    while True:
        find_sony_headsets()
        time_wait = 10
        print(f'waiting {time_wait} minutes....')
        time.sleep(time_wait * 10)