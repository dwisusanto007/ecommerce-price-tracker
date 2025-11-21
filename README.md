# 🛒 E-Commerce Price Tracker

Automated price tracking system for Indonesian e-commerce marketplaces (Tokopedia). Built with Python and Selenium for portfolio demonstration.

## ✨ Features

- 🔍 **Keyword-based search** - Search products by keyword
- 📄 **Multi-page scraping** - Scrape multiple pages of results
- 🤖 **Anti-bot detection** - Configured to avoid marketplace bot detection
- 📊 **Excel & CSV export** - Clean, formatted data ready for analysis
- 💰 **Price cleaning** - Automatic conversion of Indonesian price formats
- 🔄 **Lazy loading handling** - Auto-scroll to load all products
- ⚡ **Error handling** - Graceful degradation with partial data saving

## 📋 Requirements

- Python 3.8+
- Google Chrome browser
- ChromeDriver (matching your Chrome version)

## 🚀 Installation

1. **Clone the repository**
```bash
git clone <repository-url>
cd ecommerce-price-tracker
```

2. **Install dependencies**
```bash
pip install -r requirements.txt
```

3. **Install ChromeDriver**

Download ChromeDriver from: https://chromedriver.chromium.org/

Make sure the ChromeDriver version matches your Chrome browser version.

**For macOS/Linux:**
```bash
# Move to /usr/local/bin or add to PATH
sudo mv chromedriver /usr/local/bin/
sudo chmod +x /usr/local/bin/chromedriver
```

**For Windows:**
- Add ChromeDriver to your system PATH
- Or place it in the project directory

## 💻 Usage

### Basic Usage

Run the script:
```bash
python main.py
```

Follow the prompts:
1. Enter search keyword (e.g., "laptop gaming asus")
2. Enter number of pages to scrape (1-50)

### Example

```
============================================================
  E-COMMERCE PRICE TRACKER
  Tokopedia Product Scraper
============================================================

Enter search keyword (e.g., 'laptop gaming asus'):
> laptop gaming

How many pages to scrape? (1-50):
> 3

🔍 Searching for: 'laptop gaming'
📄 Pages to scrape: 3

⏳ Starting scraper... (This may take a few minutes)

✅ Successfully scraped 72 products!

📊 Exporting data...

✅ Data exported successfully!
   📁 Excel: ./output/tokopedia_products_20240115_143022.xlsx
   📁 CSV: ./output/tokopedia_products_20240115_143022.csv

📈 Summary:
   Total products: 72
   Price range: Rp 3,500,000 - Rp 25,000,000
   Average price: Rp 12,450,000

🎉 Scraping complete! Check the output folder for results.
```

## 📊 Output Format

The scraper generates two files:

### Excel (.xlsx)
- Formatted with bold headers
- Numeric price column (ready for calculations)
- Clickable product URLs
- Auto-sized columns

### CSV (.csv)
- UTF-8 encoded
- Compatible with Excel, Google Sheets, etc.

### Data Columns

| Column | Description | Example |
|--------|-------------|---------|
| marketplace | Marketplace name | Tokopedia |
| product_name | Full product title | Laptop Gaming ASUS ROG... |
| price | Price as integer | 15000000 |
| rating | Product rating | 4.8 |
| sold_count | Number sold | 250+ |
| store_name | Shop name | Official Store |
| store_location | City/region | Jakarta Pusat |
| product_url | Product link | https://tokopedia.com/... |

## ⚙️ Configuration

Edit `config/default_config.json` to customize:

```json
{
  "browser": {
    "headless": false,
    "disable_automation": true,
    "user_agent": "Mozilla/5.0..."
  },
  "scraping": {
    "scroll_delay": 2.0,
    "page_load_timeout": 30,
    "retry_attempts": 3,
    "retry_delay": 5
  },
  "output": {
    "directory": "./output",
    "filename_prefix": "tokopedia_products"
  }
}
```

### Configuration Options

- **headless**: Run browser in background (true/false)
- **scroll_delay**: Seconds to wait between scrolls (default: 2.0)
- **page_load_timeout**: Max seconds to wait for page load (default: 30)
- **retry_attempts**: Number of retry attempts on failure (default: 3)
- **output.directory**: Where to save output files

## 🔧 Troubleshooting

### ChromeDriver Issues

**Error: "chromedriver not found"**
- Make sure ChromeDriver is in your PATH
- Or place it in the project directory

**Error: "session not created: This version of ChromeDriver only supports Chrome version X"**
- Download ChromeDriver matching your Chrome version
- Check Chrome version: `chrome://version`

### Scraping Issues

**No products found**
- Try a different keyword
- Check if Tokopedia changed their HTML structure
- Run in non-headless mode to see what's happening

**Login wall appears**
- The script attempts to close login modals automatically
- If persistent, try running multiple times

**IP blocked / CAPTCHA**
- Tokopedia may block your IP temporarily
- Wait a few minutes and try again
- Reduce number of pages to scrape
- Increase scroll_delay in config

### Performance

**Scraping is slow**
- This is normal - we add delays to avoid detection
- Typical speed: 1-2 minutes per page
- Don't reduce delays too much or you'll get blocked

## 📝 Notes

### Legal & Ethical Considerations

- This tool is for **educational and portfolio purposes only**
- Respect Tokopedia's Terms of Service
- Don't use for commercial purposes without permission
- Add reasonable delays between requests
- Don't overload their servers

### Limitations

- **Tokopedia only**: Currently supports Tokopedia (Shopee support planned)
- **HTML changes**: May break if Tokopedia updates their website structure
- **Rate limiting**: Scraping too fast may trigger anti-bot measures
- **Dynamic content**: Some elements may not load properly

## 🎯 Portfolio Showcase Tips

1. **Take screenshots** of the Excel output with real data
2. **Document challenges** you solved (lazy loading, anti-bot, etc.)
3. **Show before/after** of price cleaning (e.g., "Rp 1.5jt" → 1500000)
4. **Highlight features**: Fallback selectors, error handling, retry logic
5. **Mention tech stack**: Python, Selenium, Pandas, openpyxl

## 🛠️ Development

### Project Structure

```
project/
├── src/
│   ├── config_manager.py      # Configuration management
│   ├── browser_driver.py      # Selenium WebDriver wrapper
│   ├── pagination_handler.py  # Scroll & pagination logic
│   ├── data_extractor.py      # HTML parsing & extraction
│   ├── price_cleaner.py       # Price string cleaning
│   ├── data_exporter.py       # Excel/CSV export
│   ├── logger_service.py      # Logging
│   ├── scraper_engine.py      # Main orchestration
│   ├── input_validator.py     # Input validation
│   ├── error_handler.py       # Retry logic
│   └── models.py              # Data models
├── tests/                     # Test files
├── config/                    # Configuration files
├── output/                    # Generated files
├── main.py                    # Entry point
└── requirements.txt           # Dependencies
```

### Running Tests

```bash
# Run all tests
pytest

# Run with verbose output
pytest -v

# Run specific test file
pytest tests/unit/test_price_cleaner.py
```

## 📄 License

This project is for educational purposes. Use responsibly.

## 🤝 Contributing

This is a portfolio project, but suggestions are welcome!

## 📧 Contact

For questions or collaboration: [Your Email/LinkedIn]

---

**⚠️ Disclaimer**: This tool is for educational purposes only. Always respect website Terms of Service and robots.txt. The author is not responsible for misuse of this tool.
