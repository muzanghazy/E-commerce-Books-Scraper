# Define your item pipelines here
#
# Don't forget to add your pipeline to the ITEM_PIPELINES setting
# See: https://docs.scrapy.org/en/latest/topics/item-pipeline.html


# useful for handling different item types with a single interface
import re
from itemadapter import ItemAdapter
from scrapy.exceptions import DropItem


class BookPipeline:

    def process_item(self, item, spider):

        adapter = ItemAdapter(item)

        # 1. Validate required fields
        if not adapter.get("title"):
            raise DropItem("Missing book title")

        if not adapter.get("price"):
            raise DropItem("Missing book price")

        if not adapter.get("product_url"):
            raise DropItem("Missing product URL")

        # 2. Clean title
        adapter["title"] = adapter["title"].strip()

        # 3. Clean and convert price
        price = adapter["price"].replace("£", "").strip()
        adapter["price"] = float(price)
        
        # 4. Convert rating to number
        rating_map = {
            "One": 1,
            "Two": 2,
            "Three": 3,
            "Four": 4,
            "Five": 5,
        }

        rating_class = adapter["rating"].split()

        if len(rating_class) > 1:
            rating_word = rating_class[1]
            adapter["rating"] = rating_map.get(rating_word)
        else:
            adapter["rating"] = None

        return item