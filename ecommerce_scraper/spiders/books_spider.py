import scrapy


class BooksSpider(scrapy.Spider):
    name = "books"

    start_urls = [
        "https://books.toscrape.com/"
    ]

    def parse(self, response):

        # Extract books from current page
        books = response.css("article.product_pod")

        for book in books:

            yield {
                "title": book.css(
                    "h3 a::attr(title)"
                ).get(),

                "price": book.css(
                    ".price_color::text"
                ).get(),

                "rating": book.css(
                    ".star-rating::attr(class)"
                ).get(),

                "availability": " ".join(
                    text.strip()
                    for text in book.css(
                        ".availability::text"
                    ).getall()
                    if text.strip()
                ),

                "product_url": response.urljoin(
                    book.css("h3 a::attr(href)").get()
                ),
            }

        # Find next page
        next_page = response.css(
            "li.next a::attr(href)"
        ).get()

        if next_page:

            next_page_url = response.urljoin(next_page)

            yield scrapy.Request(
                url=next_page_url,
                callback=self.parse
            )
