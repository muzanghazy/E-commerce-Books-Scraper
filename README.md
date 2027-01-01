# E-commerce Books Scraper

A Python-based web scraping application built with **Scrapy** to extract structured product data from [Books to Scrape](https://books.toscrape.com/).

The scraper automatically navigates through paginated product listings, visits individual product pages, extracts detailed book information, validates and transforms the collected data, and exports the results into structured JSON or CSV files.

## Key Features

- **Automated Pagination:** Follows pagination links to collect products across all listing pages.
- **Detailed Product Extraction:** Visits individual book pages to retrieve additional product information.
- **Structured Data Extraction:** Uses CSS selectors to extract product information.
- **Data Validation:** Checks required fields before processing scraped items.
- **Data Cleaning:** Removes unnecessary whitespace and normalizes text fields.
- **Price Transformation:** Converts price strings into numeric values.
- **Rating Normalization:** Maps textual star ratings to numeric values from 1 to 5.
- **Review Count Conversion:** Converts the number of reviews into integers.
- **Multiple Export Formats:** Supports JSON and CSV output.

## Data Fields

| Field               | Description                | Example                        |
| ------------------- | -------------------------- | ------------------------------ |
| `title`             | Book title                 | A Light in the Attic           |
| `price`             | Numeric book price         | 51.77                          |
| `rating`            | Rating from 1 to 5         | 3                              |
| `availability`      | Stock availability         | In stock                       |
| `product_url`       | Product page URL           | https://books.toscrape.com/... |
| `upc`               | Universal Product Code     | a897fe39b1053632               |
| `product_type`      | Product type               | Books                          |
| `price_excl_tax`    | Price excluding tax        | 51.77                          |
| `price_incl_tax`    | Price including tax        | 51.77                          |
| `tax`               | Tax amount                 | 0.00                           |
| `number_of_reviews` | Number of customer reviews | 0                              |
| `description`       | Book description           | A short description...         |
| `category`          | Book category              | Poetry                         |

_Note: Some books may not have a description on the source website._

## Tech Stack

- Python
- Scrapy
- CSS Selectors
- JSON
- CSV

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
├── sample_books.json
├── sample_books.csv
├── .gitignore
├── LICENSE
├── requirements.txt
├── scrapy.cfg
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

Export scraped data to JSON:

```bash
scrapy crawl books -O books.json
```

Export scraped data to CSV:

```bash
scrapy crawl books -O books.csv
```

The spider automatically follows pagination links and visits individual product pages to collect detailed information.

## Data Processing Workflow

1. The spider sends requests to product listing pages.
2. CSS selectors extract basic book information.
3. The spider follows each product URL to retrieve additional details.
4. Scrapy Items organize the extracted fields.
5. The Item Pipeline validates required fields and cleans the collected data.
6. Prices, ratings, and review counts are converted into appropriate numeric types.
7. Processed items are exported to JSON or CSV.

## Sample Data

This repository includes small sample datasets for previewing the scraper output:

- `sample_books.json` — Sample of 10 books in JSON format.
- `sample_books.csv` — Sample of 10 books in CSV format.

Full scraped output files are excluded from version control.

## Data Source

[Books to Scrape](https://books.toscrape.com/) — a demonstration website intended for web scraping practice.

## Version

**v1.1.0 — Detailed Product Extraction and Data Processing**
