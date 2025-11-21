# Design Document: E-Commerce Price Tracker

## Overview

E-Commerce Price Tracker adalah aplikasi command-line Python yang mengotomatisasi pengambilan data produk dari marketplace Indonesia (fokus awal: Tokopedia). Sistem ini menggunakan browser automation (Selenium) untuk mengatasi lazy loading dan anti-bot detection, kemudian mengekstrak data produk dan menyimpannya dalam format Excel dan CSV yang siap untuk analisis.

**Key Design Principles:**
- **Modular Architecture**: Pemisahan concern antara web scraping, data extraction, data cleaning, dan export
- **Resilience**: Graceful error handling dan fallback mechanisms untuk menangani perubahan struktur HTML
- **Configurability**: Parameter scraping dapat disesuaikan tanpa mengubah kode
- **Anti-Detection**: Implementasi strategi untuk menghindari deteksi sebagai bot

## Architecture

Sistem menggunakan arsitektur modular dengan separation of concerns:

```
┌─────────────────────────────────────────────────────────┐
│                     Main Application                     │
│                  (Orchestration Layer)                   │
└────────────────────┬────────────────────────────────────┘
                     │
        ┌────────────┼────────────┐
        │            │            │
        ▼            ▼            ▼
┌──────────────┐ ┌──────────────┐ ┌──────────────┐
│   Config     │ │   Browser    │ │   Logger     │
│   Manager    │ │   Driver     │ │   Service    │
└──────────────┘ └──────┬───────┘ └──────────────┘
                        │
                        ▼
                ┌──────────────┐
                │  Scraper     │
                │  Engine      │
                └──────┬───────┘
                       │
        ┌──────────────┼──────────────┐
        │              │              │
        ▼              ▼              ▼
┌──────────────┐ ┌──────────────┐ ┌──────────────┐
│  Pagination  │ │    Data      │ │    Price     │
│   Handler    │ │  Extractor   │ │   Cleaner    │
└──────────────┘ └──────────────┘ └──────────────┘
                       │
                       ▼
                ┌──────────────┐
                │    Data      │
                │   Exporter   │
                └──────────────┘
```

**Flow:**
1. Main Application membaca konfigurasi dan input user
2. Browser Driver menginisialisasi Chrome dengan anti-detection settings
3. Scraper Engine mengkoordinasikan proses scraping
4. Pagination Handler menangani scroll dan navigasi halaman
5. Data Extractor mengambil informasi dari HTML elements
6. Price Cleaner membersihkan dan mengkonversi data harga
7. Data Exporter menyimpan hasil ke Excel dan CSV

## Components and Interfaces

### 1. Config Manager

**Responsibility:** Mengelola konfigurasi aplikasi dari file atau environment variables.

**Interface:**
```python
class ConfigManager:
    def load_config(self, config_path: Optional[str] = None) -> Dict[str, Any]
    def get(self, key: str, default: Any = None) -> Any
    def get_browser_options(self) -> List[str]
    def get_scroll_delay(self) -> float
    def get_output_path(self) -> str
```

**Configuration Schema:**
```python
{
    "browser": {
        "headless": False,
        "disable_automation": True,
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

### 2. Browser Driver

**Responsibility:** Menginisialisasi dan mengelola Selenium WebDriver dengan anti-detection configuration.

**Interface:**
```python
class BrowserDriver:
    def __init__(self, config: ConfigManager)
    def initialize(self) -> webdriver.Chrome
    def navigate_to(self, url: str) -> None
    def wait_for_element(self, selector: str, timeout: int = 10) -> WebElement
    def execute_script(self, script: str) -> Any
    def quit(self) -> None
```

**Anti-Detection Strategies:**
- Disable `--enable-automation` flag
- Set `excludeSwitches: ['enable-automation']`
- Remove `navigator.webdriver` property via JavaScript
- Use realistic user agent
- Add random delays between actions

### 3. Pagination Handler

**Responsibility:** Menangani lazy loading dengan scroll dan navigasi antar halaman.

**Interface:**
```python
class PaginationHandler:
    def __init__(self, driver: BrowserDriver, config: ConfigManager)
    def scroll_to_load_all(self) -> None
    def has_next_page(self) -> bool
    def go_to_next_page(self) -> bool
    def get_current_page_number(self) -> int
```

**Scroll Strategy:**
1. Get current scroll height
2. Scroll down by viewport height
3. Wait for configured delay
4. Check if new content loaded
5. Repeat until footer reached or no new content

### 4. Data Extractor

**Responsibility:** Mengekstrak informasi produk dari HTML elements dengan fallback mechanisms.

**Interface:**
```python
class DataExtractor:
    def __init__(self, driver: BrowserDriver)
    def find_product_containers(self) -> List[WebElement]
    def extract_product_data(self, container: WebElement) -> ProductData
    def extract_with_fallback(self, container: WebElement, selectors: List[str]) -> Optional[str]
```

**Selector Strategy (Priority Order):**
1. `data-testid` attributes
2. Semantic HTML tags with specific attributes
3. Parent-child structural relationships
4. XPath based on text content
5. Last resort: stable class patterns (avoid random hashes)

**Example Selectors for Tokopedia:**
```python
SELECTORS = {
    "product_container": [
        "[data-testid='divProductWrapper']",
        "div[class*='product']",
        "//div[contains(@class, 'css-') and .//img and .//span[contains(text(), 'Rp')]]"
    ],
    "product_name": [
        "[data-testid='spnProductName']",
        "span[class*='name']",
        ".//span[not(contains(text(), 'Rp'))]"
    ],
    "price": [
        "[data-testid='spnProductPrice']",
        "span[class*='price']",
        ".//span[contains(text(), 'Rp')]"
    ],
    # ... similar for other fields
}
```

### 5. Price Cleaner

**Responsibility:** Mengkonversi string harga menjadi integer.

**Interface:**
```python
class PriceCleaner:
    @staticmethod
    def clean_price(price_str: str) -> int
    @staticmethod
    def parse_abbreviation(value: str, unit: str) -> int
```

**Cleaning Logic:**
1. Remove "Rp" prefix and whitespace
2. Handle abbreviations: "jt" → ×1,000,000, "rb" → ×1,000
3. Remove thousand separators (dots)
4. Convert to integer
5. Return 0 if parsing fails

**Examples:**
- "Rp 1.500.000" → 1500000
- "Rp 1.5jt" → 1500000
- "Rp 250rb" → 250000

### 6. Data Exporter

**Responsibility:** Menyimpan data ke Excel dan CSV dengan formatting yang tepat.

**Interface:**
```python
class DataExporter:
    def __init__(self, config: ConfigManager)
    def export_to_excel(self, data: List[ProductData], filename: str) -> str
    def export_to_csv(self, data: List[ProductData], filename: str) -> str
    def format_dataframe(self, df: pd.DataFrame) -> pd.DataFrame
```

**Export Features:**
- Auto-generate filename dengan timestamp
- Format price column sebagai numeric
- Add hyperlinks untuk product URLs
- Set column widths untuk readability

### 7. Logger Service

**Responsibility:** Logging aktivitas dan error untuk debugging.

**Interface:**
```python
class LoggerService:
    def __init__(self, log_file: str = "scraper.log")
    def info(self, message: str) -> None
    def warning(self, message: str) -> None
    def error(self, message: str, exc_info: bool = False) -> None
```

### 8. Scraper Engine

**Responsibility:** Mengkoordinasikan seluruh proses scraping.

**Interface:**
```python
class ScraperEngine:
    def __init__(self, config: ConfigManager, logger: LoggerService)
    def scrape(self, keyword: str, num_pages: int) -> List[ProductData]
    def scrape_page(self) -> List[ProductData]
    def handle_error(self, error: Exception) -> None
```

## Data Models

### ProductData

```python
@dataclass
class ProductData:
    marketplace: str          # "Tokopedia" or "Shopee"
    product_name: str         # Full product title
    price: int                # Cleaned price as integer
    rating: Optional[float]   # Rating value (e.g., 4.8)
    sold_count: str           # Sold count (e.g., "10rb+")
    store_location: str       # City/Region
    store_name: str           # Shop name
    product_url: str          # Full product URL
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert to dictionary for DataFrame creation"""
        return asdict(self)
```

### ScraperConfig

```python
@dataclass
class ScraperConfig:
    headless: bool = False
    scroll_delay: float = 2.0
    page_load_timeout: int = 30
    retry_attempts: int = 3
    retry_delay: int = 5
    output_directory: str = "./output"
    
    @classmethod
    def from_dict(cls, config_dict: Dict[str, Any]) -> 'ScraperConfig':
        """Create config from dictionary"""
        pass
```



## Correctness Properties

*A property is a characteristic or behavior that should hold true across all valid executions of a system—essentially, a formal statement about what the system should do. Properties serve as the bridge between human-readable specifications and machine-verifiable correctness guarantees.*

### Acceptance Criteria Testing Prework

**Requirement 1 - User Input**

1.1 WHEN the user starts the script THEN the Price Tracker System SHALL prompt for search keyword input
- Thoughts: This is about UI behavior - ensuring prompts appear. This is testable as an example.
- Testable: yes - example

1.2 WHEN the user provides a search keyword THEN the Price Tracker System SHALL accept any non-empty string as valid input
- Thoughts: This is about input validation across all possible non-empty strings. We can generate random non-empty strings and verify they're accepted.
- Testable: yes - property

1.3 WHEN the user starts the script THEN the Price Tracker System SHALL prompt for the number of pages to scrape
- Thoughts: This is about UI behavior - ensuring prompts appear. This is testable as an example.
- Testable: yes - example

1.4 WHEN the user provides page count THEN the Price Tracker System SHALL validate that the input is a positive integer
- Thoughts: This is about validation logic that should work for all inputs. We can generate random inputs (positive integers, negative, zero, non-integers) and verify validation works correctly.
- Testable: yes - property

1.5 WHERE the user provides a store URL THEN the Price Tracker System SHALL accept the URL as an alternative to keyword search
- Thoughts: This is about accepting URLs as input. We can test with various URL formats.
- Testable: yes - property

**Requirement 2 - Browser Automation**

2.1-2.5: These are about browser initialization and configuration
- Thoughts: These are integration tests about browser setup, not pure properties. They test specific behaviors.
- Testable: yes - example

**Requirement 3 - Lazy Loading**

3.1-3.5: These are about scroll behavior and timing
- Thoughts: These test specific scroll mechanics and are integration-level tests.
- Testable: yes - example

**Requirement 4 - Data Extraction**

4.1 WHEN product elements are loaded THEN the Data Extractor SHALL identify each product container on the page
- Thoughts: This is about the extractor finding all containers. For any page with N products, the extractor should find N containers.
- Testable: yes - property

4.2-4.9: Extract specific fields from containers
- Thoughts: For any product container, extraction should return data in the expected format. This is a property about all containers.
- Testable: yes - property

**Requirement 5 - Price Cleaning**

5.1 WHEN the Data Extractor retrieves a price string THEN the Price Cleaner SHALL remove the "Rp" prefix
- Thoughts: For any price string with "Rp", cleaning should remove it. This is a property.
- Testable: yes - property

5.2 WHEN the Price Cleaner processes price text THEN the Price Cleaner SHALL remove thousand separators (dots)
- Thoughts: For any price with dots, they should be removed. This is a property.
- Testable: yes - property

5.3 WHEN the price contains abbreviations like "jt" or "rb" THEN the Price Cleaner SHALL convert them to full numeric values
- Thoughts: For any price with abbreviations, conversion should be correct. This is a property.
- Testable: yes - property

5.4 WHEN price cleaning is complete THEN the Price Cleaner SHALL return an integer value
- Thoughts: For any valid price string, output should be an integer. This is a property.
- Testable: yes - property

5.5 IF the price cannot be parsed THEN the Price Cleaner SHALL return zero or null value
- Thoughts: For any unparseable input, should return 0 or None. This is an edge case property.
- Testable: edge-case

**Requirement 6 - Pagination**

6.1-6.5: These are about pagination logic and navigation
- Thoughts: These test specific pagination behaviors and state management.
- Testable: yes - example

**Requirement 7 - Data Export**

7.1 WHEN all data extraction is complete THEN the Excel Exporter SHALL create a pandas DataFrame with the collected data
- Thoughts: For any list of ProductData, should create a DataFrame. This is a property.
- Testable: yes - property

7.2 WHEN the DataFrame is created THEN the Excel Exporter SHALL include columns for marketplace, product name, price, rating, sold count, location, store name, and URL
- Thoughts: For any DataFrame created, it should have all required columns. This is a property.
- Testable: yes - property

7.3-7.4: Export to files
- Thoughts: For any DataFrame, export should create valid files. This is a round-trip property.
- Testable: yes - property

7.5 WHEN the Excel file is created THEN the price column SHALL be formatted as numeric type for calculations
- Thoughts: For any exported Excel file, price column should be numeric. This is a property.
- Testable: yes - property

**Requirement 8 - Error Handling**

8.1 IF an element cannot be found during extraction THEN the Data Extractor SHALL record a default value and continue processing
- Thoughts: For any missing element, system should continue with default value. This is an edge case.
- Testable: edge-case

8.2 IF the Web Driver encounters a network error THEN the Price Tracker System SHALL retry the request with exponential backoff
- Thoughts: This is about retry logic behavior. This is testable as an example.
- Testable: yes - example

8.3-8.5: Error logging and graceful degradation
- Thoughts: These are about error handling behavior. Testable as examples.
- Testable: yes - example

**Requirement 9 - Stable Selectors**

9.1-9.5: These are about selector strategy and fallback mechanisms
- Thoughts: These are implementation details about how selectors work. The property is that extraction should succeed despite selector changes.
- Testable: yes - property

**Requirement 10 - Configuration**

10.1-10.5: These are about configuration loading and application
- Thoughts: For any valid config, system should apply it correctly. This is a property.
- Testable: yes - property

### Property Reflection

After reviewing all properties, I identify the following consolidations:

1. **Price cleaning properties (5.1-5.4)** can be combined into a single comprehensive property: "Price cleaning produces valid integers"
2. **Data extraction properties (4.2-4.9)** can be combined: "All required fields are extracted from containers"
3. **Export properties (7.2, 7.5)** can be combined: "Exported data has correct structure and types"

### Properties

**Property 1: Non-empty input acceptance**
*For any* non-empty string provided as search keyword, the system should accept it as valid input.
**Validates: Requirements 1.2**

**Property 2: Page count validation**
*For any* input provided as page count, the system should accept it if and only if it is a positive integer.
**Validates: Requirements 1.4**

**Property 3: URL input acceptance**
*For any* valid URL string provided as store URL, the system should accept it as an alternative to keyword search.
**Validates: Requirements 1.5**

**Property 4: Product container identification**
*For any* search results page with N products, the Data Extractor should identify exactly N product containers.
**Validates: Requirements 4.1**

**Property 5: Complete data extraction**
*For any* product container, the Data Extractor should extract all required fields (marketplace, product name, price, rating, sold count, location, store name, URL) or default values if fields are missing.
**Validates: Requirements 4.2, 4.3, 4.4, 4.5, 4.6, 4.7, 4.8, 4.9**

**Property 6: Price cleaning correctness**
*For any* valid Indonesian price string (with "Rp", dots, or abbreviations "jt"/"rb"), the Price Cleaner should return the correct integer value with all formatting removed.
**Validates: Requirements 5.1, 5.2, 5.3, 5.4**

**Property 7: Price cleaning round-trip**
*For any* integer price value, if we format it as an Indonesian price string and then clean it, we should get back the original integer value.
**Validates: Requirements 5.1, 5.2, 5.4**

**Property 8: Invalid price handling**
*For any* unparseable price string, the Price Cleaner should return 0 or None without raising an exception.
**Validates: Requirements 5.5**

**Property 9: DataFrame creation**
*For any* list of ProductData objects, the Excel Exporter should create a pandas DataFrame with the same number of rows.
**Validates: Requirements 7.1**

**Property 10: DataFrame structure**
*For any* DataFrame created from product data, it should contain exactly these columns: marketplace, product_name, price, rating, sold_count, store_location, store_name, product_url, and the price column should be numeric type.
**Validates: Requirements 7.2, 7.5**

**Property 11: Export round-trip**
*For any* list of ProductData, if we export to Excel/CSV and then read it back, the data should be equivalent (allowing for type conversions).
**Validates: Requirements 7.3, 7.4**

**Property 12: Selector fallback resilience**
*For any* product container, if the primary selector fails, the Data Extractor should attempt fallback selectors and successfully extract data or return a default value.
**Validates: Requirements 9.1, 9.2, 9.4, 9.5**

**Property 13: Configuration application**
*For any* valid configuration dictionary, the system should apply all specified settings (browser options, delays, output paths) correctly.
**Validates: Requirements 10.1, 10.2, 10.3, 10.4**

**Property 14: Default configuration**
*For any* missing configuration value, the system should use a sensible default value and continue execution.
**Validates: Requirements 10.5**

## Error Handling

### Error Categories

1. **Network Errors**
   - Connection timeout
   - DNS resolution failure
   - HTTP errors (403, 429, 503)
   - **Strategy**: Exponential backoff retry (max 3 attempts)

2. **Element Not Found Errors**
   - Selector doesn't match any element
   - Element not visible/interactable
   - **Strategy**: Use fallback selectors, record default value, continue

3. **Parsing Errors**
   - Invalid price format
   - Unexpected data structure
   - **Strategy**: Return default value (0, None, empty string), log warning

4. **Anti-Bot Detection**
   - CAPTCHA challenge
   - IP blocking
   - Login wall
   - **Strategy**: Log error, save partial data, terminate gracefully

5. **File I/O Errors**
   - Permission denied
   - Disk full
   - Invalid path
   - **Strategy**: Log error, suggest alternative path, terminate

### Error Handling Patterns

```python
# Pattern 1: Retry with exponential backoff
def retry_with_backoff(func, max_attempts=3, base_delay=2):
    for attempt in range(max_attempts):
        try:
            return func()
        except NetworkError as e:
            if attempt == max_attempts - 1:
                raise
            delay = base_delay * (2 ** attempt)
            time.sleep(delay)

# Pattern 2: Fallback chain
def extract_with_fallback(element, selectors):
    for selector in selectors:
        try:
            return element.find_element(By.CSS_SELECTOR, selector).text
        except NoSuchElementException:
            continue
    return None  # All selectors failed

# Pattern 3: Graceful degradation
def scrape_page():
    products = []
    try:
        containers = find_product_containers()
        for container in containers:
            try:
                product = extract_product_data(container)
                products.append(product)
            except Exception as e:
                logger.warning(f"Failed to extract product: {e}")
                continue  # Skip this product, continue with others
    except Exception as e:
        logger.error(f"Page scraping failed: {e}")
        if products:  # Save partial data
            export_data(products)
    return products
```

### Logging Strategy

- **INFO**: Normal operations (page loaded, data extracted, file saved)
- **WARNING**: Recoverable errors (element not found, using default value)
- **ERROR**: Serious errors (network failure, anti-bot detection, export failure)

Log format: `[TIMESTAMP] [LEVEL] [COMPONENT] Message`

Example: `[2024-01-15 14:30:22] [WARNING] [DataExtractor] Rating not found for product, using default value 0.0`

## Testing Strategy

### Unit Testing

Unit tests will verify individual components in isolation:

**Components to test:**
- `PriceCleaner`: Test price string parsing with various formats
- `ConfigManager`: Test configuration loading and default values
- `DataExtractor`: Test selector fallback logic (with mock HTML)
- `DataExporter`: Test DataFrame creation and formatting

**Example unit tests:**
```python
def test_price_cleaner_removes_rp_prefix():
    assert PriceCleaner.clean_price("Rp 100.000") == 100000

def test_price_cleaner_handles_jt_abbreviation():
    assert PriceCleaner.clean_price("Rp 1.5jt") == 1500000

def test_config_manager_uses_defaults():
    config = ConfigManager()
    assert config.get("nonexistent_key", "default") == "default"
```

### Property-Based Testing

Property-based tests will verify universal properties across many randomly generated inputs using **Hypothesis** (Python PBT library).

**Configuration:**
- Minimum 100 iterations per property test
- Each test tagged with format: `# Feature: ecommerce-price-tracker, Property N: [property text]`

**Key properties to test:**

1. **Price Cleaning Properties**
   - Generate random price strings with various formats
   - Verify output is always an integer
   - Verify round-trip consistency

2. **Input Validation Properties**
   - Generate random strings (empty, non-empty, special chars)
   - Verify validation logic is consistent

3. **Data Structure Properties**
   - Generate random ProductData lists
   - Verify DataFrame has correct structure
   - Verify export/import round-trip

4. **Configuration Properties**
   - Generate random config dictionaries
   - Verify all settings are applied correctly

**Example property test:**
```python
from hypothesis import given, strategies as st

@given(st.text(min_size=1))
def test_property_non_empty_input_acceptance(keyword):
    # Feature: ecommerce-price-tracker, Property 1: Non-empty input acceptance
    # For any non-empty string, system should accept it
    result = validate_keyword(keyword)
    assert result is True

@given(st.integers(min_value=1, max_value=100))
def test_property_page_count_validation_positive(page_count):
    # Feature: ecommerce-price-tracker, Property 2: Page count validation
    # For any positive integer, validation should pass
    result = validate_page_count(page_count)
    assert result is True

@given(st.integers(max_value=0))
def test_property_page_count_validation_non_positive(page_count):
    # Feature: ecommerce-price-tracker, Property 2: Page count validation
    # For any non-positive integer, validation should fail
    result = validate_page_count(page_count)
    assert result is False
```

### Integration Testing

Integration tests will verify component interactions:

- Browser initialization with anti-detection settings
- Scroll behavior and lazy loading handling
- End-to-end scraping flow (mock HTML pages)
- Error handling and retry logic

### Manual Testing Checklist

For portfolio demonstration:
1. Run script with keyword "laptop gaming"
2. Verify browser opens and navigates correctly
3. Verify scrolling behavior loads all products
4. Verify Excel file is created with correct data
5. Verify price column is numeric and can be summed
6. Test error scenarios (invalid input, network issues)

## Implementation Notes

### Technology Stack

- **Python**: 3.8+
- **Selenium**: 4.x (browser automation)
- **ChromeDriver**: Latest stable version
- **Pandas**: Data manipulation and export
- **openpyxl**: Excel file writing
- **Hypothesis**: Property-based testing
- **pytest**: Test framework

### Development Phases

**Phase 1: Core Infrastructure**
- Config management
- Browser driver setup
- Logging service

**Phase 2: Scraping Engine**
- Pagination handler
- Data extractor with fallback selectors
- Price cleaner

**Phase 3: Data Export**
- DataFrame creation
- Excel/CSV export with formatting

**Phase 4: Error Handling & Testing**
- Retry logic
- Graceful degradation
- Unit and property tests

### Performance Considerations

- **Scroll delay**: Balance between loading time and scraping speed (default: 2 seconds)
- **Page load timeout**: Prevent indefinite waiting (default: 30 seconds)
- **Memory management**: Process data in batches for large datasets
- **Browser resources**: Use headless mode for production, headed for debugging

### Security & Ethics

- **Rate limiting**: Add delays between requests to avoid overwhelming servers
- **Robots.txt**: Respect marketplace policies (note: this is for educational/portfolio purposes)
- **Data privacy**: Don't store personal information beyond what's publicly displayed
- **Terms of Service**: Users should be aware of marketplace ToS regarding scraping

### Future Enhancements

- Support for Shopee marketplace
- Scheduled scraping with cron jobs
- Price change notifications
- Data visualization dashboard
- API endpoint for programmatic access
- Proxy rotation for IP blocking mitigation
