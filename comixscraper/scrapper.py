import requests

from bs4 import BeautifulSoup

from typing import Protocol

from urllib.parse import quote_plus

class Comic:
    def __init__(self, name: str, price: float, link: str):
        self.name = name;
        self.price = price
        self.link = link

    def __str__(self):
        return f'R$ {self.price:.2f} | {self.name}: {self.link}'

class Shop(Protocol):
    def search(self, term: str) -> list[Comic]:
        pass

class PaniniShop:
    def search(self, term: str) -> list[Comic]:
        url: str = 'https://panini.com.br/catalogsearch/result/?q=' + quote_plus(term)

        soup = self._parse_html(url)

        items = soup.find_all(class_='product-item-link')

        if len(items) == 0:
            return [];

        buffer: list[Comic] = []

        for item in items:
            if 'href' not in item.attrs:
                continue
            link = item['href']

            price: float = self._extract_min_price(link)

            buffer.append(Comic(item.get_text(), price, link))

        return buffer

    def _extract_min_price(self, url: str) -> float:
        soup = self._parse_html(url)

        prices = soup.find_all(class_='price')

        comic_prices: list[float] = []

        for price in prices:
            comic_prices.append(float(price.text[3:].replace(',', '.').replace('.', '', 1)))

        return min(comic_prices)

    def _parse_html(self, url: str):
        page = requests.get(url)

        return BeautifulSoup(page.content, 'html.parser')

class Searcher:
    def __init__(self, shops: list[Shop]):
        self.shops = shops;

    def search(self, term: str) -> list[Comic]:
        comics: list[Comic] = []

        for shop in self.shops:
            results: list[Comic] = shop.search(term);

            comics.extend(results)

        comics.sort(key=lambda comic: comic.price)

        return comics
