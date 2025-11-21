# Technology Stack

## Core Technologies

- **Python**: 3.8+
- **Selenium**: 4.x for browser automation
- **ChromeDriver**: Latest stable version
- **Pandas**: Data manipulation and export
- **openpyxl**: Excel file writing

## Testing Framework

- **pytest**: Test runner
- **Hypothesis**: Property-based testing library (minimum 100 iterations per property test)

## Project Structure

```
project/
├── src/              # Source code
├── tests/            # Test files
├── config/           # Configuration files
└── output/           # Generated Excel/CSV files
```

## Common Commands

### Setup
```bash
# Install dependencies
pip install -r requirements.txt

# Install ChromeDriver (ensure it matches your Chrome version)
# Download from: https://chromedriver.chromium.org/
```

### Running the Application
```bash
# Run the main script
python main.py

# Run with specific configuration
python main.py --config config/custom_config.json

# Run in headless mode
python main.py --headless
```

### Testing
```bash
# Run all tests
pytest

# Run unit tests only
pytest tests/unit/

# Run property-based tests
pytest tests/property/

# Run integration tests
pytest tests/integration/

# Run with verbose output
pytest -v

# Run specific test file
pytest tests/unit/test_price_cleaner.py
```

## Key Dependencies

- `selenium>=4.0.0` - Browser automation
- `pandas>=1.3.0` - Data manipulation
- `openpyxl>=3.0.0` - Excel file handling
- `hypothesis>=6.0.0` - Property-based testing
- `pytest>=7.0.0` - Testing framework

## Configuration

Configuration is managed via JSON files in the `config/` directory. Default configuration includes:
- Browser options (headless mode, user agent)
- Scraping parameters (scroll delay, timeouts, retry attempts)
- Output settings (directory, filename prefix)
