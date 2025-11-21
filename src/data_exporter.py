"""Data export to Excel and CSV formats."""

import pandas as pd
import os
from datetime import datetime
from typing import List, Optional
from openpyxl import load_workbook
from openpyxl.styles import Font

from src.config_manager import ConfigManager
from src.logger_service import LoggerService
from src.models import ProductData


class DataExporter:
    """Exports product data to Excel and CSV formats."""
    
    def __init__(self, config: ConfigManager, logger: LoggerService):
        """Initialize DataExporter.
        
        Args:
            config: Configuration manager
            logger: Logger service
        """
        self.config = config
        self.logger = logger
    
    def export_to_excel(self, data: List[ProductData], filename: Optional[str] = None) -> str:
        """Export data to Excel file with formatting.
        
        Args:
            data: List of ProductData objects
            filename: Custom filename (optional)
            
        Returns:
            Path to created Excel file
        """
        if not data:
            self.logger.warning("No data to export", "DataExporter")
            return ""
        
        # Create DataFrame
        df = self._create_dataframe(data)
        df = self.format_dataframe(df)
        
        # Generate filename
        if not filename:
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            prefix = self.config.get('output.filename_prefix', 'tokopedia_products')
            filename = f"{prefix}_{timestamp}.xlsx"
        
        # Ensure output directory exists
        output_dir = self.config.get_output_path()
        if not os.path.exists(output_dir):
            os.makedirs(output_dir)
        
        filepath = os.path.join(output_dir, filename)
        
        # Export to Excel
        try:
            df.to_excel(filepath, index=False, engine='openpyxl')
            
            # Add formatting
            self._format_excel_file(filepath)
            
            self.logger.info(f"Data exported to Excel: {filepath}", "DataExporter")
            return filepath
            
        except Exception as e:
            self.logger.error(f"Failed to export Excel: {e}", "DataExporter", exc_info=True)
            raise
    
    def export_to_csv(self, data: List[ProductData], filename: Optional[str] = None) -> str:
        """Export data to CSV file.
        
        Args:
            data: List of ProductData objects
            filename: Custom filename (optional)
            
        Returns:
            Path to created CSV file
        """
        if not data:
            self.logger.warning("No data to export", "DataExporter")
            return ""
        
        # Create DataFrame
        df = self._create_dataframe(data)
        df = self.format_dataframe(df)
        
        # Generate filename
        if not filename:
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            prefix = self.config.get('output.filename_prefix', 'tokopedia_products')
            filename = f"{prefix}_{timestamp}.csv"
        
        # Ensure output directory exists
        output_dir = self.config.get_output_path()
        if not os.path.exists(output_dir):
            os.makedirs(output_dir)
        
        filepath = os.path.join(output_dir, filename)
        
        # Export to CSV
        try:
            df.to_csv(filepath, index=False, encoding='utf-8-sig')
            self.logger.info(f"Data exported to CSV: {filepath}", "DataExporter")
            return filepath
            
        except Exception as e:
            self.logger.error(f"Failed to export CSV: {e}", "DataExporter", exc_info=True)
            raise
    
    def _create_dataframe(self, data: List[ProductData]) -> pd.DataFrame:
        """Create pandas DataFrame from ProductData list.
        
        Args:
            data: List of ProductData objects
            
        Returns:
            pandas DataFrame
        """
        data_dicts = [product.to_dict() for product in data]
        return pd.DataFrame(data_dicts)
    
    def format_dataframe(self, df: pd.DataFrame) -> pd.DataFrame:
        """Format DataFrame columns and types.
        
        Args:
            df: Input DataFrame
            
        Returns:
            Formatted DataFrame
        """
        # Ensure price is numeric
        if 'price' in df.columns:
            df['price'] = pd.to_numeric(df['price'], errors='coerce').fillna(0).astype(int)
        
        # Ensure rating is numeric
        if 'rating' in df.columns:
            df['rating'] = pd.to_numeric(df['rating'], errors='coerce')
        
        # Reorder columns for better readability
        column_order = [
            'marketplace',
            'product_name',
            'price',
            'rating',
            'sold_count',
            'store_name',
            'store_location',
            'product_url'
        ]
        
        # Only reorder columns that exist
        existing_columns = [col for col in column_order if col in df.columns]
        df = df[existing_columns]
        
        return df
    
    def _format_excel_file(self, filepath: str) -> None:
        """Add formatting to Excel file.
        
        Args:
            filepath: Path to Excel file
        """
        try:
            wb = load_workbook(filepath)
            ws = wb.active
            
            # Make header bold
            for cell in ws[1]:
                cell.font = Font(bold=True)
            
            # Set column widths
            column_widths = {
                'A': 15,  # marketplace
                'B': 50,  # product_name
                'C': 15,  # price
                'D': 10,  # rating
                'E': 15,  # sold_count
                'F': 25,  # store_name
                'G': 20,  # store_location
                'H': 60   # product_url
            }
            
            for col, width in column_widths.items():
                ws.column_dimensions[col].width = width
            
            # Add hyperlinks to product URLs
            if 'product_url' in [cell.value for cell in ws[1]]:
                url_col_idx = None
                for idx, cell in enumerate(ws[1], 1):
                    if cell.value == 'product_url':
                        url_col_idx = idx
                        break
                
                if url_col_idx:
                    for row in range(2, ws.max_row + 1):
                        cell = ws.cell(row=row, column=url_col_idx)
                        if cell.value:
                            cell.hyperlink = cell.value
                            cell.font = Font(color="0563C1", underline="single")
            
            wb.save(filepath)
            
        except Exception as e:
            self.logger.warning(f"Failed to format Excel file: {e}", "DataExporter")
