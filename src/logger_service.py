"""Logging service for the price tracker system."""

import logging
import os
from datetime import datetime
from typing import Optional


class LoggerService:
    """Centralized logging service for debugging and monitoring."""
    
    def __init__(self, log_file: str = "scraper.log", log_dir: str = "logs"):
        """Initialize LoggerService.
        
        Args:
            log_file: Name of the log file
            log_dir: Directory to store log files
        """
        self.log_dir = log_dir
        self.log_file = log_file
        self.logger = self._setup_logger()
    
    def _setup_logger(self) -> logging.Logger:
        """Set up Python logging with file and console handlers.
        
        Returns:
            Configured logger instance
        """
        # Create logs directory if it doesn't exist
        if not os.path.exists(self.log_dir):
            os.makedirs(self.log_dir)
        
        log_path = os.path.join(self.log_dir, self.log_file)
        
        # Create logger
        logger = logging.getLogger('price_tracker')
        logger.setLevel(logging.DEBUG)
        
        # Avoid duplicate handlers
        if logger.handlers:
            return logger
        
        # File handler
        file_handler = logging.FileHandler(log_path, encoding='utf-8')
        file_handler.setLevel(logging.DEBUG)
        
        # Console handler
        console_handler = logging.StreamHandler()
        console_handler.setLevel(logging.INFO)
        
        # Formatter
        formatter = logging.Formatter(
            '[%(asctime)s] [%(levelname)s] [%(name)s] %(message)s',
            datefmt='%Y-%m-%d %H:%M:%S'
        )
        
        file_handler.setFormatter(formatter)
        console_handler.setFormatter(formatter)
        
        logger.addHandler(file_handler)
        logger.addHandler(console_handler)
        
        return logger
    
    def info(self, message: str, component: Optional[str] = None) -> None:
        """Log info message.
        
        Args:
            message: Log message
            component: Component name (optional)
        """
        if component:
            self.logger.info(f"[{component}] {message}")
        else:
            self.logger.info(message)
    
    def warning(self, message: str, component: Optional[str] = None) -> None:
        """Log warning message.
        
        Args:
            message: Log message
            component: Component name (optional)
        """
        if component:
            self.logger.warning(f"[{component}] {message}")
        else:
            self.logger.warning(message)
    
    def error(self, message: str, component: Optional[str] = None, exc_info: bool = False) -> None:
        """Log error message.
        
        Args:
            message: Log message
            component: Component name (optional)
            exc_info: Include exception traceback
        """
        if component:
            self.logger.error(f"[{component}] {message}", exc_info=exc_info)
        else:
            self.logger.error(message, exc_info=exc_info)
    
    def debug(self, message: str, component: Optional[str] = None) -> None:
        """Log debug message.
        
        Args:
            message: Log message
            component: Component name (optional)
        """
        if component:
            self.logger.debug(f"[{component}] {message}")
        else:
            self.logger.debug(message)
