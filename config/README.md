# Configuration Guide

## Configuration File

The scraper uses `default_config.json` for configuration. You can create a custom config file and pass it to the scraper.

## Configuration Options

### Browser Settings

```json
"browser": {
  "headless": false,
  "disable_automation": true,
  "user_agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36"
}
```

- **headless** (boolean): Run browser in background without GUI
  - `false`: Show browser window (recommended for debugging)
  - `true`: Run in background (faster, but can't see what's happening)

- **disable_automation** (boolean): Disable automation detection
  - `true`: Recommended to avoid bot detection
  - `false`: May trigger anti-bot measures

- **user_agent** (string): Custom user agent string
  - Use a realistic user agent to avoid detection
  - Update periodically to match current browsers

### Scraping Settings

```json
"scraping": {
  "scroll_delay": 2.0,
  "page_load_timeout": 30,
  "retry_attempts": 3,
  "retry_delay": 5
}
```

- **scroll_delay** (float): Seconds to wait between scroll actions
  - Default: `2.0`
  - Lower values: Faster but may miss products or trigger detection
  - Higher values: Slower but more reliable
  - Recommended range: 1.5 - 3.0

- **page_load_timeout** (integer): Maximum seconds to wait for page load
  - Default: `30`
  - Increase if you have slow internet
  - Decrease for faster failure on broken pages

- **retry_attempts** (integer): Number of retry attempts on failure
  - Default: `3`
  - Recommended range: 2 - 5

- **retry_delay** (integer): Base delay in seconds for exponential backoff
  - Default: `5`
  - Actual delays: 5s, 10s, 20s (exponential)

### Output Settings

```json
"output": {
  "directory": "./output",
  "filename_prefix": "tokopedia_products"
}
```

- **directory** (string): Where to save output files
  - Default: `"./output"`
  - Can be absolute or relative path
  - Directory will be created if it doesn't exist

- **filename_prefix** (string): Prefix for output filenames
  - Default: `"tokopedia_products"`
  - Timestamp will be appended automatically
  - Example: `tokopedia_products_20240115_143022.xlsx`

## Example Configurations

### Fast Scraping (Risky)

```json
{
  "browser": {
    "headless": true,
    "disable_automation": true,
    "user_agent": "Mozilla/5.0..."
  },
  "scraping": {
    "scroll_delay": 1.0,
    "page_load_timeout": 20,
    "retry_attempts": 2,
    "retry_delay": 3
  },
  "output": {
    "directory": "./output",
    "filename_prefix": "fast_scrape"
  }
}
```

⚠️ **Warning**: May trigger anti-bot detection

### Safe Scraping (Recommended)

```json
{
  "browser": {
    "headless": false,
    "disable_automation": true,
    "user_agent": "Mozilla/5.0..."
  },
  "scraping": {
    "scroll_delay": 2.5,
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

✅ **Recommended** for reliable scraping

### Debug Mode

```json
{
  "browser": {
    "headless": false,
    "disable_automation": true,
    "user_agent": "Mozilla/5.0..."
  },
  "scraping": {
    "scroll_delay": 3.0,
    "page_load_timeout": 60,
    "retry_attempts": 1,
    "retry_delay": 5
  },
  "output": {
    "directory": "./debug_output",
    "filename_prefix": "debug"
  }
}
```

🔍 **Use for**: Debugging selector issues or page loading problems

## Tips

1. **Start with default config** - It's already optimized for most cases
2. **Increase delays if blocked** - If you get blocked, increase `scroll_delay`
3. **Use headless for production** - Faster and uses less resources
4. **Keep user agent updated** - Update periodically to match current browsers
5. **Don't scrape too fast** - Respect the website and avoid detection

## Troubleshooting

### Getting Blocked?
- Increase `scroll_delay` to 3.0 or higher
- Increase `retry_delay` to 10
- Reduce number of pages to scrape

### Products Not Loading?
- Increase `scroll_delay` to 3.0
- Increase `page_load_timeout` to 60
- Run in non-headless mode to see what's happening

### Slow Performance?
- Set `headless` to `true`
- Decrease `scroll_delay` to 1.5 (but be careful)
- Decrease `page_load_timeout` to 20
