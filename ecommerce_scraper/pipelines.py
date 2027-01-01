import re
from itemadapter import ItemAdapter
from scrapy.exceptions import DropItem


class BookPipeline:

    def process_item(self, item, spider):

        adapter = ItemAdapter(item)

        # 1. Validate required fields
        required_fields = ["title", "price", "product_url"]

        for field in required_fields:
            if not adapter.get(field):
                raise DropItem(f"Missing required field: {field}")

        # 2. Clean text fields
        text_fields = [
            "title",
            "availability",
            "product_type",
            "category",
            "description",
        ]

        for field in text_fields:
            value = adapter.get(field)
            if isinstance(value, str):
                adapter[field] = " ".join(value.split())

        # 3. Clean and convert prices
        def clean_price(value):
            if value is None:
                return None

            cleaned = re.sub(r"[£,\s]", "", str(value))

            try:
                return float(cleaned)
            except ValueError:
                return None

        adapter["price"] = clean_price(adapter.get("price"))

        if adapter["price"] is None:
            raise DropItem("Invalid book price")

        for field in ["price_excl_tax", "price_incl_tax", "tax"]:
            value = adapter.get(field)
            if value is not None:
                adapter[field] = clean_price(value)

        # 4. Convert rating to number
        rating_map = {
            "One": 1,
            "Two": 2,
            "Three": 3,
            "Four": 4,
            "Five": 5,
        }

        rating = adapter.get("rating")

        if isinstance(rating, str):
            rating_words = rating.split()
            adapter["rating"] = rating_map.get(
                rating_words[-1]
            ) if rating_words else None

        # 5. Convert number of reviews to integer
        reviews = adapter.get("number_of_reviews")

        if reviews is not None:
            try:
                adapter["number_of_reviews"] = int(reviews)
            except (ValueError, TypeError):
                adapter["number_of_reviews"] = None

        return item
