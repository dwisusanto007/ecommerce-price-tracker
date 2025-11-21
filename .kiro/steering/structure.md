# Project Structure and Architecture

## Directory Organization

```
project/
├── src/
│   ├── config_manager.py      # Configuration loading and management
│   ├── browser_driver.py      # Selenium WebDriver with anti-detection
│   ├── pagination_handler.py  # Scroll and page navigation logic
│   ├── data_extractor.py      # HTML parsing and data extraction
│   ├── price_cleaner.py       # Price string cleaning utilities
│   ├── data_exporter.py       # Excel/CSV export functionality
│   ├── logger_service.py      # Logging configuration
│   ├── scraper_engine.py      # Main orchestration logic
│   └── models.py              # Data models (ProductData, ScraperConfig)
├── tests/
│   ├── unit/                  # Unit tests for individual components
│   ├── property/              # Property-based tests (Hypothesis)
│   └── integration/           # Integration tests
├── config/
│   └── default_config.json    # Default configuration template
├── output/                    # Generated Excel/CSV files
├── main.py                    # CLI entry point
└── requirements.txt           # Python dependencies
```

## Architecture Pattern

**Modular architecture** with separation of concerns:

1. **Config Manager**: Loads and provides configuration values
2. **Browser Driver**: Manages Selenium WebDriver with anti-detection settings
3. **Pagination Handler**: Handles lazy loading via scrolling and page navigation
4. **Data Extractor**: Extracts product information using fallback selector chains
5. **Price Cleaner**: Converts Indonesian price strings to integers
6. **Data Exporter**: Saves data to Excel/CSV with proper formatting
7. **Logger Service**: Centralized logging for debugging and monitoring
8. **Scraper Engine**: Orchestrates the entire scraping workflow

## Data Flow

```
User Input → Config Manager → Browser Driver → Scraper Engine
                                                      ↓
                                              Pagination Handler
                                                      ↓
                                              Data Extractor
                                                      ↓
                                              Price Cleaner
                                                      ↓
                                              Data Exporter → Excel/CSV Files
```

## Key Design Principles

### Selector Strategy (Priority Order)
1. `data-testid` attributes (most stable)
2. Semantic HTML tags with specific attributes
3. Parent-child structural relationships
4. XPath based on text content
5. Stable class patterns (avoid random hashes)

### Error Handling Patterns
- **Network errors**: Exponential backoff retry (max 3 attempts)
- **Element not found**: Use fallback selectors, record default values
- **Parsing errors**: Return safe defaults (0, None, empty string)
- **Anti-bot detection**: Log error, save partial data, terminate gracefully

### Anti-Detection Strategies
- Disable `--enable-automation` flag
- Remove `navigator.webdriver` property via JavaScript
- Use realistic user agent strings
- Add random delays between actions
- Respect rate limits

## Code Conventions

### Naming
- Classes: PascalCase (e.g., `DataExtractor`)
- Functions/methods: snake_case (e.g., `clean_price()`)
- Constants: UPPER_SNAKE_CASE (e.g., `SELECTORS`)
- Private methods: prefix with underscore (e.g., `_extract_with_fallback()`)

### Type Hints
Use type hints for all function signatures:
```python
def clean_price(price_str: str) -> int:
    pass
```

### Docstrings
Use Google-style docstrings for all public classes and methods:
```python
def extract_product_data(self, container: WebElement) -> ProductData:
    """Extract all product information from a container element.
    
    Args:
        container: Selenium WebElement containing product data
        
    Returns:
        ProductData object with extracted information
        
    Raises:
        ExtractionError: If critical data cannot be extracted
    """
```

### Testing
- Property tests must run minimum 100 iterations
- Tag property tests with: `# Feature: ecommerce-price-tracker, Property N: [description]`
- Use descriptive test names: `test_property_price_cleaning_correctness`
- Mock external dependencies in unit tests
- Use real browser instances only in integration tests

## Configuration Schema

Configuration files use JSON format with this structure:
```json
{
  "browser": {
    "headless": false,
    "disable_automation": true,
    "user_agent": "custom_user_agent_string"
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
