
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

            item["title"] = book.css(
                "h3 a::attr(title)"
            ).get()

            item["price"] = book.css(
                ".price_color::text"
            ).get()

            item["rating"] = book.css(
                ".star-rating::attr(class)"
            ).get()

            item["availability"] = " ".join(
                text.strip()
                for text in book.css(
                    ".availability::text"
                ).getall()
                if text.strip()
            )

            item["product_url"] = response.urljoin(
                book.css("h3 a::attr(href)").get()
            )

            # Follow product URL to get book details
            yield response.follow(
                item["product_url"],
                callback=self.parse_book_details,
                cb_kwargs={"item": item}
            )

        # Find next page
        next_page = response.css(
            "li.next a::attr(href)"
        ).get()

        if next_page:
            yield response.follow(
                next_page,
                callback=self.parse
            )

    def parse_book_details(self, response, item):
        # Extract product information from the table
        item["upc"] = response.css(
            "table.table-striped tr:nth-child(1) td::text"
        ).get()

        item["product_type"] = response.css(
            "table.table-striped tr:nth-child(2) td::text"
        ).get()

        item["price_excl_tax"] = response.css(
            "table.table-striped tr:nth-child(3) td::text"
        ).get()

        item["price_incl_tax"] = response.css(
            "table.table-striped tr:nth-child(4) td::text"
        ).get()

        item["tax"] = response.css(
            "table.table-striped tr:nth-child(5) td::text"
        ).get()

        item["number_of_reviews"] = response.css(
            "table.table-striped tr:nth-child(7) td::text"
        ).get()

        # Extract product description
        item["description"] = response.css(
            "#product_description + p::text"
        ).get()

        # Extract category
        item["category"] = response.css(
            "ul.breadcrumb li:nth-child(3) a::text"
        ).get()

        yield item
