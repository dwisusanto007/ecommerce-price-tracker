# Implementation Plan

- [x] 1. Set up project structure and dependencies
  - Create directory structure: `src/`, `tests/`, `config/`, `output/`
  - Create `requirements.txt` with dependencies: selenium, pandas, openpyxl, hypothesis, pytest
  - Create `setup.py` or `pyproject.toml` for package configuration
  - Create `.gitignore` for Python project
  - _Requirements: 10.1_

- [ ] 2. Implement configuration management
  - [x] 2.1 Create ConfigManager class
    - Implement `load_config()` to read from JSON/YAML file
    - Implement `get()` method with default value support
    - Implement helper methods: `get_browser_options()`, `get_scroll_delay()`, `get_output_path()`
    - _Requirements: 10.1, 10.2, 10.3, 10.4, 10.5_

  - [ ]* 2.2 Write property test for configuration
    - **Property 13: Configuration application**
    - **Validates: Requirements 10.1, 10.2, 10.3, 10.4**

  - [ ]* 2.3 Write property test for default values
    - **Property 14: Default configuration**
    - **Validates: Requirements 10.5**

  - [x] 2.4 Create default config file template
    - Create `config/default_config.json` with sensible defaults
    - Document all configuration options
    - _Requirements: 10.5_

- [ ] 3. Implement logging service
  - [x] 3.1 Create LoggerService class
    - Set up Python logging with file and console handlers
    - Implement `info()`, `warning()`, `error()` methods
    - Configure log format with timestamp, level, and component
    - _Requirements: 8.4_

  - [ ]* 3.2 Write unit tests for logging
    - Test log file creation
    - Test log message formatting
    - _Requirements: 8.4_

- [ ] 4. Implement price cleaning functionality
  - [x] 4.1 Create PriceCleaner class
    - Implement `clean_price()` static method
    - Handle "Rp" prefix removal
    - Handle thousand separator (dots) removal
    - Implement `parse_abbreviation()` for "jt" and "rb"
    - Handle parsing errors gracefully
    - _Requirements: 5.1, 5.2, 5.3, 5.4, 5.5_

  - [ ]* 4.2 Write property test for price cleaning correctness
    - **Property 6: Price cleaning correctness**
    - **Validates: Requirements 5.1, 5.2, 5.3, 5.4**

  - [ ]* 4.3 Write property test for price cleaning round-trip
    - **Property 7: Price cleaning round-trip**
    - **Validates: Requirements 5.1, 5.2, 5.4**

  - [ ]* 4.4 Write property test for invalid price handling
    - **Property 8: Invalid price handling**
    - **Validates: Requirements 5.5**

  - [ ]* 4.5 Write unit tests for edge cases
    - Test empty string
    - Test various abbreviation formats
    - Test malformed prices
    - _Requirements: 5.5_

- [ ] 5. Implement data models
  - [x] 5.1 Create ProductData dataclass
    - Define all fields: marketplace, product_name, price, rating, sold_count, store_location, store_name, product_url
    - Implement `to_dict()` method
    - Add type hints
    - _Requirements: 4.2, 4.3, 4.4, 4.5, 4.6, 4.7, 4.8, 4.9_

  - [x] 5.2 Create ScraperConfig dataclass
    - Define configuration fields with defaults
    - Implement `from_dict()` class method
    - _Requirements: 10.1, 10.5_

  - [ ]* 5.3 Write unit tests for data models
    - Test ProductData creation and to_dict()
    - Test ScraperConfig from_dict()
    - _Requirements: 4.2-4.9, 10.1_

- [ ] 6. Implement browser driver with anti-detection
  - [x] 6.1 Create BrowserDriver class
    - Implement `initialize()` to create Chrome WebDriver
    - Add anti-detection options: disable automation flags, custom user agent
    - Implement `navigate_to()` method
    - Implement `wait_for_element()` with explicit waits
    - Implement `execute_script()` for JavaScript execution
    - Implement `quit()` for cleanup
    - _Requirements: 2.1, 2.2, 2.3, 2.4_

  - [ ]* 6.2 Write integration test for browser initialization
    - Test browser launches with correct options
    - Test anti-detection settings are applied
    - Test navigation works
    - _Requirements: 2.1, 2.2, 2.3_

  - [x] 6.3 Implement login wall detection and handling
    - Detect login modal/overlay
    - Log warning and attempt to continue
    - _Requirements: 2.5_

- [ ] 7. Implement pagination handler
  - [x] 7.1 Create PaginationHandler class
    - Implement `scroll_to_load_all()` with incremental scrolling
    - Add configurable delays between scrolls
    - Detect when footer is reached
    - Implement `has_next_page()` to check for next page button
    - Implement `go_to_next_page()` for navigation
    - Implement `get_current_page_number()` for tracking
    - _Requirements: 3.1, 3.2, 3.3, 3.4, 3.5, 6.1, 6.2, 6.3, 6.4, 6.5_

  - [ ]* 7.2 Write integration test for scrolling
    - Test scroll behavior with mock page
    - Test footer detection
    - _Requirements: 3.1, 3.2, 3.3_

  - [ ]* 7.3 Write integration test for pagination
    - Test page navigation
    - Test page count tracking
    - _Requirements: 6.1, 6.2, 6.3, 6.4, 6.5_

- [ ] 8. Implement data extractor with fallback selectors
  - [x] 8.1 Create selector configuration
    - Define SELECTORS dictionary with fallback chains for each field
    - Prioritize data-testid, then semantic tags, then structural relationships
    - Document Tokopedia-specific selectors
    - _Requirements: 9.1, 9.2, 9.3, 9.4_

  - [x] 8.2 Create DataExtractor class
    - Implement `find_product_containers()` to locate all products
    - Implement `extract_with_fallback()` to try multiple selectors
    - Implement `extract_product_data()` to extract all fields from container
    - Handle missing elements with default values
    - _Requirements: 4.1, 4.2, 4.3, 4.4, 4.5, 4.6, 4.7, 4.8, 4.9, 8.1, 9.1, 9.2, 9.4, 9.5_

  - [ ]* 8.3 Write property test for complete data extraction
    - **Property 5: Complete data extraction**
    - **Validates: Requirements 4.2, 4.3, 4.4, 4.5, 4.6, 4.7, 4.8, 4.9**

  - [ ]* 8.4 Write property test for selector fallback resilience
    - **Property 12: Selector fallback resilience**
    - **Validates: Requirements 9.1, 9.2, 9.4, 9.5**

  - [ ]* 8.5 Write unit tests for extraction with mock HTML
    - Test extraction with valid HTML
    - Test extraction with missing elements
    - Test fallback selector chain
    - _Requirements: 4.1, 8.1, 9.5_

- [ ] 9. Implement data exporter
  - [x] 9.1 Create DataExporter class
    - Implement `export_to_excel()` to save as .xlsx
    - Implement `export_to_csv()` to save as .csv
    - Implement `format_dataframe()` to set column types and formatting
    - Add timestamp to filenames
    - Format price column as numeric
    - Add hyperlinks for product URLs in Excel
    - _Requirements: 7.1, 7.2, 7.3, 7.4, 7.5, 7.6_

  - [ ]* 9.2 Write property test for DataFrame creation
    - **Property 9: DataFrame creation**
    - **Validates: Requirements 7.1**

  - [ ]* 9.3 Write property test for DataFrame structure
    - **Property 10: DataFrame structure**
    - **Validates: Requirements 7.2, 7.5**

  - [ ]* 9.4 Write property test for export round-trip
    - **Property 11: Export round-trip**
    - **Validates: Requirements 7.3, 7.4**

  - [ ]* 9.5 Write unit tests for export functionality
    - Test Excel file creation
    - Test CSV file creation
    - Test filename generation with timestamp
    - _Requirements: 7.3, 7.4, 7.6_

- [ ] 10. Implement error handling and retry logic
  - [x] 10.1 Create retry decorator with exponential backoff
    - Implement `retry_with_backoff()` decorator
    - Configure max attempts and base delay
    - Handle network errors specifically
    - _Requirements: 8.2_

  - [x] 10.2 Add error handling to DataExtractor
    - Wrap extraction in try-except blocks
    - Record default values on element not found
    - Continue processing on individual product failures
    - _Requirements: 8.1_

  - [x] 10.3 Add graceful termination on critical errors
    - Detect anti-bot blocking (CAPTCHA, IP block)
    - Save partial data before termination
    - Log error with timestamp
    - _Requirements: 8.3, 8.5_

  - [ ]* 10.4 Write integration tests for error handling
    - Test retry logic with simulated network errors
    - Test graceful degradation with partial data
    - Test error logging
    - _Requirements: 8.1, 8.2, 8.3, 8.4, 8.5_

- [ ] 11. Implement main scraper engine
  - [x] 11.1 Create ScraperEngine class
    - Implement `scrape()` method to orchestrate full scraping process
    - Implement `scrape_page()` to scrape single page
    - Integrate all components: driver, pagination, extractor, exporter
    - Handle errors and coordinate retry logic
    - _Requirements: 1.1, 1.2, 1.3, 1.4, 1.5, 3.5, 6.5_

  - [ ]* 11.2 Write integration test for full scraping flow
    - Test end-to-end scraping with mock HTML pages
    - Test multi-page scraping
    - _Requirements: 3.5, 6.5_

- [ ] 12. Implement user input handling
  - [x] 12.1 Create input validation functions
    - Implement `validate_keyword()` for non-empty strings
    - Implement `validate_page_count()` for positive integers
    - Implement `validate_url()` for store URLs
    - _Requirements: 1.2, 1.4, 1.5_

  - [ ]* 12.2 Write property test for non-empty input acceptance
    - **Property 1: Non-empty input acceptance**
    - **Validates: Requirements 1.2**

  - [ ]* 12.3 Write property test for page count validation
    - **Property 2: Page count validation**
    - **Validates: Requirements 1.4**

  - [ ]* 12.4 Write property test for URL input acceptance
    - **Property 3: URL input acceptance**
    - **Validates: Requirements 1.5**

  - [x] 12.5 Create main CLI interface
    - Prompt user for search keyword or URL
    - Prompt user for number of pages
    - Display validation errors
    - Show progress during scraping
    - Display output file path on completion
    - _Requirements: 1.1, 1.3, 7.6_

- [ ] 13. Create main entry point
  - [x] 13.1 Create main.py script
    - Initialize ConfigManager and LoggerService
    - Get user input
    - Initialize and run ScraperEngine
    - Handle top-level exceptions
    - Display results to user
    - _Requirements: 1.1, 1.3, 7.6, 8.3, 8.4_

  - [ ] 13.2 Add command-line argument support (optional enhancement)
    - Support `--keyword`, `--pages`, `--config` arguments
    - Support `--headless` flag for headless mode
    - _Requirements: 1.1, 1.3_

- [ ] 14. Checkpoint - Ensure all tests pass
  - Ensure all tests pass, ask the user if questions arise.

- [ ] 15. Create documentation
  - [x] 15.1 Create README.md
    - Project description and features
    - Installation instructions
    - Usage examples
    - Configuration guide
    - Troubleshooting section
    - Portfolio showcase tips

  - [x] 15.2 Create example configuration file
    - Document all configuration options
    - Provide sensible defaults
    - Add comments explaining each option

  - [x] 15.3 Add code documentation
    - Add docstrings to all classes and methods
    - Add inline comments for complex logic
    - Document selector strategies

- [ ] 16. Final testing and validation
  - [ ] 16.1 Run full test suite
    - Execute all unit tests
    - Execute all property-based tests
    - Execute all integration tests
    - Verify 100+ iterations for property tests

  - [ ] 16.2 Manual end-to-end testing
    - Test with real Tokopedia search (e.g., "laptop gaming")
    - Verify browser automation works
    - Verify scrolling loads all products
    - Verify data extraction is accurate
    - Verify Excel file is created and formatted correctly
    - Verify price column is numeric and summable
    - Test error scenarios (invalid input, network issues)

  - [ ] 16.3 Portfolio preparation
    - Take screenshots of Excel output with data
    - Document any limitations or known issues
    - Prepare demo script for showcasing
