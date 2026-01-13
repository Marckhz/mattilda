"""
Logging configuration with file rotation every 15 minutes.
"""
import logging
from logging.handlers import TimedRotatingFileHandler
from pathlib import Path


def setup_logging(log_level: str = "INFO") -> None:
    """
    Set up logging configuration with file rotation every 15 minutes.
    
    Args:
        log_level: Logging level (DEBUG, INFO, WARNING, ERROR, CRITICAL)
    """
    # Create logs directory if it doesn't exist
    logs_dir = Path("logs")
    logs_dir.mkdir(exist_ok=True)
    
    # Convert string level to logging level
    numeric_level = getattr(logging, log_level.upper(), logging.INFO)
    
    # Clear existing handlers
    root_logger = logging.getLogger()
    root_logger.handlers.clear()
    
    # Set root logger level
    root_logger.setLevel(numeric_level)
    
    # Create formatters
    detailed_formatter = logging.Formatter(
        '%(asctime)s - %(name)s - %(levelname)s - %(filename)s:%(lineno)d - %(message)s',
        datefmt='%Y-%m-%d %H:%M:%S'
    )
    
    console_formatter = logging.Formatter(
        '%(asctime)s - %(levelname)s - %(name)s - %(message)s',
        datefmt='%Y-%m-%d %H:%M:%S'
    )
    
    # Console handler (for development)
    console_handler = logging.StreamHandler()
    console_handler.setLevel(numeric_level)
    console_handler.setFormatter(console_formatter)
    root_logger.addHandler(console_handler)
    
    # File handler with rotation every 15 minutes
    # Using 'M' for minutes, interval=15, backupCount to keep old files
    log_file = logs_dir / "app.log"
    file_handler = TimedRotatingFileHandler(
        filename=str(log_file),
        when='M',  # Minutes
        interval=15,  # Every 15 minutes
        backupCount=100,  # Keep last 100 files
        encoding='utf-8'
    )
    # Set custom suffix format for rotated files: app.log.20240112_1430
    file_handler.suffix = "%Y%m%d_%H%M"
    file_handler.setLevel(numeric_level)
    file_handler.setFormatter(detailed_formatter)
    root_logger.addHandler(file_handler)
    
    # Separate error log file
    error_log_file = logs_dir / "error.log"
    error_handler = TimedRotatingFileHandler(
        filename=str(error_log_file),
        when='M',
        interval=15,
        backupCount=100,
        encoding='utf-8'
    )
    # Set custom suffix format for rotated files: error.log.20240112_1430
    error_handler.suffix = "%Y%m%d_%H%M"
    error_handler.setLevel(logging.ERROR)
    error_handler.setFormatter(detailed_formatter)
    root_logger.addHandler(error_handler)
    
    # Now that logging is configured, log the setup completion
    root_logger.info("Logging configured successfully")
    root_logger.info(f"Log files will be created in: {logs_dir.absolute()}")
    root_logger.info("Log files will rotate every 15 minutes")
