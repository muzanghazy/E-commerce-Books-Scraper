from urllib import response

import scrapy
from ecommerce_scraper.items import BookItem


class BooksSpider(scrapy.Spider):
    name = "books"

    start_urls = [
        "https://books.toscrape.com/"
    ]

    def parse(self, response):
        # Extract books from current page
        books = response.css("article.product_pod")

        for book in books:
            item = BookItem()

            item["title"] = book.css("h3 a::attr(title)").get()

            item["price"] = book.css(
                ".price_color::text"
            ).get()

            item["rating"] = book.css(
                ".star-rating::attr(class)"
            ).get()

            item["availability"] = " ".join(
                text.strip()
                for text in book.css(".availability::text").getall()
                if text.strip()
            )

            item["product_url"] = response.urljoin(
                book.css("h3 a::attr(href)").get()
            )

            yield item
        # Find next page
        next_page = response.css("li.next a::attr(href)").get()

        if next_page:
            yield response.follow(next_page, callback=self.parse)
