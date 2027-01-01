# E-commerce Books Scraper

A Python-based web scraping application built with **Scrapy** to extract structured product data from [Books to Scrape](https://books.toscrape.com/).

The scraper automatically navigates through paginated product listings, extracts book information, validates and transforms the collected data, and exports the results into structured JSON or CSV files.

## Key Features

- **Automated Pagination:** Follows pagination links to collect products across all listing pages.
- **Structured Data Extraction:** Extracts product information using CSS selectors.
- **Data Validation:** Checks required fields before processing scraped items.
- **Data Cleaning:** Removes unnecessary whitespace and normalizes extracted values.
- **Price Transformation:** Converts price strings into numeric values.
- **Rating Normalization:** Maps textual star ratings to numeric values from 1 to 5.
- **Multiple Export Formats:** Supports JSON and CSV output.

## Data Fields

| Field          | Description               | Example                        |
| -------------- | ------------------------- | ------------------------------ |
| `title`        | Book title                | A Light in the Attic           |
| `price`        | Numeric book price        | 51.77                          |
| `rating`       | Rating from 1 to 5        | 3                              |
| `availability` | Stock availability        | In stock                       |
| `product_url`  | Absolute product page URL | https://books.toscrape.com/... |

## Tech Stack

- Python
- Scrapy
- CSS Selectors

## Project Structure

```text
ecommerce-scraper/
│
├── ecommerce_scraper/
│   ├── spiders/
│   │   └── books_spider.py
│   │
│   ├── items.py
│   ├── pipelines.py
│   ├── settings.py
│   └── __init__.py
│
├── .gitignore
├── requirements.txt
└── README.md
```

## Installation & Setup

### 1. Clone the repository

```bash
git clone https://github.com/muzanghazy/E-commerce-Books-Scraper.git
cd E-commerce-Books-Scraper
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

### 3. Activate the environment

Windows:

```bash
venv\Scripts\activate
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

## Running the Scraper

Run the spider and export the collected data to JSON:

```bash
scrapy crawl books -O books.json
```

Export the results to CSV:

```bash
scrapy crawl books -O books.csv
```

The scraper automatically follows the available pagination links until the final listing page is reached.

## Data Processing Workflow

1. The spider sends requests to the product listing pages.
2. CSS selectors extract product information from HTML.
3. Scrapy Items organize the extracted fields.
4. The Item Pipeline validates and cleans the collected data.
5. Processed items are exported to JSON or CSV.

## Data Source

[Books to Scrape](https://books.toscrape.com/) — a demonstration website intended for web scraping practice.

## Version

**v1.0.0 — Basic E-commerce Books Scraper**
