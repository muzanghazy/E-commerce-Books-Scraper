
import scrapy


class BookItem(scrapy.Item):
    # Listing information
    title = scrapy.Field()
    price = scrapy.Field()
    rating = scrapy.Field()
    availability = scrapy.Field()
    product_url = scrapy.Field()

    # Product details
    upc = scrapy.Field()
    product_type = scrapy.Field()
    price_excl_tax = scrapy.Field()
    price_incl_tax = scrapy.Field()
    tax = scrapy.Field()
    number_of_reviews = scrapy.Field()
    description = scrapy.Field()
    category = scrapy.Field()
