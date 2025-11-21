# Requirements Document

## Introduction

E-Commerce Price Tracker adalah sistem otomatis berbasis Python yang mengambil data produk dari marketplace Indonesia (Tokopedia dan Shopee) berdasarkan kata kunci pencarian atau URL toko. Sistem ini dirancang untuk membantu reseller, dropshipper, brand owner, dan market researcher dalam memantau harga kompetitor dan menganalisis tren produk. Output sistem berupa file Excel (.xlsx) dan CSV yang berisi informasi lengkap produk termasuk harga, rating, jumlah terjual, dan lokasi toko.

## Glossary

- **Price Tracker System**: Sistem Python yang mengotomatisasi pengambilan data produk dari marketplace
- **Web Driver**: Komponen Selenium atau Playwright yang mengontrol browser untuk mengakses halaman web
- **Lazy Loading**: Teknik pemuatan konten web secara bertahap saat user melakukan scroll
- **Data Extractor**: Modul yang mengambil informasi produk dari elemen HTML
- **Excel Exporter**: Komponen yang mengubah data menjadi format Excel (.xlsx)
- **Anti-Bot Detection**: Sistem keamanan marketplace yang mendeteksi aktivitas otomatis
- **Pagination Handler**: Komponen yang menangani navigasi antar halaman hasil pencarian
- **Price Cleaner**: Fungsi yang mengubah format harga teks menjadi angka integer

## Requirements

### Requirement 1

**User Story:** Sebagai pengguna, saya ingin memasukkan kata kunci pencarian atau URL toko, sehingga sistem dapat mengambil data produk yang relevan.

#### Acceptance Criteria

1. WHEN the user starts the script THEN the Price Tracker System SHALL prompt for search keyword input
2. WHEN the user provides a search keyword THEN the Price Tracker System SHALL accept any non-empty string as valid input
3. WHEN the user starts the script THEN the Price Tracker System SHALL prompt for the number of pages to scrape
4. WHEN the user provides page count THEN the Price Tracker System SHALL validate that the input is a positive integer
5. WHERE the user provides a store URL THEN the Price Tracker System SHALL accept the URL as an alternative to keyword search

### Requirement 2

**User Story:** Sebagai pengguna, saya ingin sistem mengakses marketplace Tokopedia dengan browser automation, sehingga data produk dapat diambil dari halaman yang menggunakan lazy loading.

#### Acceptance Criteria

1. WHEN the Price Tracker System initializes THEN the Web Driver SHALL launch a Chrome browser with anti-detection configuration
2. WHEN the Web Driver launches THEN the Price Tracker System SHALL disable automation control features to avoid bot detection
3. WHEN the search keyword is provided THEN the Web Driver SHALL navigate to the Tokopedia search results page
4. WHEN the page loads THEN the Web Driver SHALL wait for the product container elements to appear
5. IF the marketplace displays a login wall THEN the Price Tracker System SHALL handle the interruption gracefully

### Requirement 3

**User Story:** Sebagai pengguna, saya ingin sistem menangani lazy loading dengan scroll otomatis, sehingga semua produk di halaman dapat dimuat dan diambil datanya.

#### Acceptance Criteria

1. WHEN the search results page loads THEN the Pagination Handler SHALL scroll down the page incrementally
2. WHILE scrolling down THEN the Pagination Handler SHALL pause between scroll actions to allow content loading
3. WHEN the page footer is reached THEN the Pagination Handler SHALL stop scrolling
4. WHEN scrolling is complete THEN the Data Extractor SHALL have access to all loaded product elements
5. WHEN multiple pages are requested THEN the Pagination Handler SHALL repeat the scroll process for each page

### Requirement 4

**User Story:** Sebagai pengguna, saya ingin sistem mengekstrak informasi lengkap setiap produk, sehingga saya mendapatkan data yang komprehensif untuk analisis.

#### Acceptance Criteria

1. WHEN product elements are loaded THEN the Data Extractor SHALL identify each product container on the page
2. WHEN a product container is identified THEN the Data Extractor SHALL extract the marketplace name
3. WHEN a product container is identified THEN the Data Extractor SHALL extract the product title
4. WHEN a product container is identified THEN the Data Extractor SHALL extract the price value
5. WHEN a product container is identified THEN the Data Extractor SHALL extract the rating value
6. WHEN a product container is identified THEN the Data Extractor SHALL extract the sold count
7. WHEN a product container is identified THEN the Data Extractor SHALL extract the store location
8. WHEN a product container is identified THEN the Data Extractor SHALL extract the store name
9. WHEN a product container is identified THEN the Data Extractor SHALL extract the product URL

### Requirement 5

**User Story:** Sebagai pengguna, saya ingin data harga dibersihkan dari format teks menjadi angka, sehingga saya dapat melakukan perhitungan matematis di Excel.

#### Acceptance Criteria

1. WHEN the Data Extractor retrieves a price string THEN the Price Cleaner SHALL remove the "Rp" prefix
2. WHEN the Price Cleaner processes price text THEN the Price Cleaner SHALL remove thousand separators (dots)
3. WHEN the price contains abbreviations like "jt" or "rb" THEN the Price Cleaner SHALL convert them to full numeric values
4. WHEN price cleaning is complete THEN the Price Cleaner SHALL return an integer value
5. IF the price cannot be parsed THEN the Price Cleaner SHALL return zero or null value

### Requirement 6

**User Story:** Sebagai pengguna, saya ingin sistem menangani pagination untuk mengambil data dari multiple halaman, sehingga saya dapat mengumpulkan dataset yang lebih besar.

#### Acceptance Criteria

1. WHEN the current page scraping is complete THEN the Pagination Handler SHALL check if more pages are requested
2. WHEN more pages are needed THEN the Pagination Handler SHALL navigate to the next page
3. WHEN navigating to next page THEN the Pagination Handler SHALL use URL parameter modification or click next button
4. WHEN page navigation occurs THEN the Pagination Handler SHALL wait for the new page to load completely
5. WHEN the requested number of pages is reached THEN the Pagination Handler SHALL stop pagination

### Requirement 7

**User Story:** Sebagai pengguna, saya ingin data yang terkumpul disimpan dalam format Excel dan CSV, sehingga saya dapat membuka dan menganalisis data dengan mudah.

#### Acceptance Criteria

1. WHEN all data extraction is complete THEN the Excel Exporter SHALL create a pandas DataFrame with the collected data
2. WHEN the DataFrame is created THEN the Excel Exporter SHALL include columns for marketplace, product name, price, rating, sold count, location, store name, and URL
3. WHEN the DataFrame is ready THEN the Excel Exporter SHALL save the data to an Excel file with .xlsx extension
4. WHEN the DataFrame is ready THEN the Excel Exporter SHALL save the data to a CSV file
5. WHEN the Excel file is created THEN the price column SHALL be formatted as numeric type for calculations
6. WHEN the export is complete THEN the Price Tracker System SHALL display the output file path to the user

### Requirement 8

**User Story:** Sebagai pengguna, saya ingin sistem menangani error dengan graceful degradation, sehingga script tidak crash ketika menemui masalah.

#### Acceptance Criteria

1. IF an element cannot be found during extraction THEN the Data Extractor SHALL record a default value and continue processing
2. IF the Web Driver encounters a network error THEN the Price Tracker System SHALL retry the request with exponential backoff
3. IF the marketplace blocks the request THEN the Price Tracker System SHALL log the error and terminate gracefully
4. WHEN any error occurs THEN the Price Tracker System SHALL log the error message with timestamp
5. WHEN partial data is collected before an error THEN the Excel Exporter SHALL save the available data before termination

### Requirement 9

**User Story:** Sebagai pengguna, saya ingin sistem menggunakan selector HTML yang stabil, sehingga script tetap berfungsi meskipun marketplace mengubah class name.

#### Acceptance Criteria

1. WHEN identifying product elements THEN the Data Extractor SHALL prioritize data-testid attributes over class names
2. WHEN data-testid is not available THEN the Data Extractor SHALL use parent-child structural relationships
3. WHEN extracting data THEN the Data Extractor SHALL avoid relying on dynamically generated class names
4. WHEN multiple selector strategies are available THEN the Data Extractor SHALL implement fallback mechanisms
5. IF all selector strategies fail for an element THEN the Data Extractor SHALL skip that data point and continue

### Requirement 10

**User Story:** Sebagai developer, saya ingin sistem memiliki konfigurasi yang dapat disesuaikan, sehingga parameter scraping dapat diubah tanpa memodifikasi kode.

#### Acceptance Criteria

1. WHEN the Price Tracker System initializes THEN the system SHALL load configuration from a config file or environment variables
2. WHERE configuration includes browser options THEN the Web Driver SHALL apply those options during initialization
3. WHERE configuration includes delay timings THEN the Pagination Handler SHALL use those values for scroll pauses
4. WHERE configuration includes output file paths THEN the Excel Exporter SHALL save files to the specified locations
5. WHEN configuration is missing THEN the Price Tracker System SHALL use sensible default values
