# 🚀 Quick Start Guide

Get up and running in 5 minutes!

## Prerequisites

- Python 3.8 or higher installed
- Google Chrome browser installed
- Internet connection

## Step 1: Install Dependencies

```bash
pip install -r requirements.txt
```

This will install:
- selenium (browser automation)
- pandas (data manipulation)
- openpyxl (Excel export)
- hypothesis (property-based testing)
- pytest (testing framework)

## Step 2: Install ChromeDriver

### Option A: Automatic (Recommended)

```bash
pip install webdriver-manager
```

Then the script will auto-download the correct ChromeDriver.

### Option B: Manual

1. Check your Chrome version: Open Chrome → `chrome://version`
2. Download matching ChromeDriver: https://chromedriver.chromium.org/
3. Extract and move to PATH:

**macOS/Linux:**
```bash
sudo mv chromedriver /usr/local/bin/
sudo chmod +x /usr/local/bin/chromedriver
```

**Windows:**
- Add ChromeDriver folder to System PATH
- Or place `chromedriver.exe` in project folder

## Step 3: Run the Scraper

```bash
python main.py
```

## Step 4: Enter Your Search

```
Enter search keyword (e.g., 'laptop gaming asus'):
> laptop gaming

How many pages to scrape? (1-50):
> 2
```

## Step 5: Wait for Results

The scraper will:
1. Open Chrome browser
2. Navigate to Tokopedia
3. Search for your keyword
4. Scroll to load all products
5. Extract product data
6. Save to Excel and CSV

**Typical time:** 1-2 minutes per page

## Step 6: Check Output

Your files will be in the `output/` folder:
- `tokopedia_products_YYYYMMDD_HHMMSS.xlsx`
- `tokopedia_products_YYYYMMDD_HHMMSS.csv`

## 🎉 That's It!

You now have a working price tracker!

## Next Steps

- **Customize config**: Edit `config/default_config.json`
- **Read full docs**: Check `README.md`
- **Troubleshoot**: See troubleshooting section in README

## Common Issues

### "chromedriver not found"
→ Install ChromeDriver (see Step 2)

### "No products found"
→ Try a different keyword or check internet connection

### Browser opens but nothing happens
→ Tokopedia may have changed their HTML. Check logs in `logs/scraper.log`

### Getting blocked
→ Increase `scroll_delay` in config to 3.0 or higher

## Tips for Success

1. **Start small**: Try 1-2 pages first
2. **Use specific keywords**: "laptop gaming asus" better than just "laptop"
3. **Don't scrape too fast**: Respect the website
4. **Check logs**: If something fails, check `logs/scraper.log`

## Example Output

```
✅ Successfully scraped 48 products!

📊 Exporting data...

✅ Data exported successfully!
   📁 Excel: ./output/tokopedia_products_20240115_143022.xlsx
   📁 CSV: ./output/tokopedia_products_20240115_143022.csv

📈 Summary:
   Total products: 48
   Price range: Rp 5,000,000 - Rp 20,000,000
   Average price: Rp 12,500,000
```

## Need Help?

- Check `README.md` for detailed documentation
- Check `config/README.md` for configuration options
- Check `logs/scraper.log` for error details

Happy scraping! 🎯
