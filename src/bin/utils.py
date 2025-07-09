"""
utils.py
Generic helpers for logging and other utilities.
"""
import logging

def setup_logging(level=logging.INFO):
    """
    Configure logging for any Python module or project.
    Args:
        level: Logging level (default: logging.INFO)
    Returns:
        Configured logger instance.
    """
    logging.basicConfig(level=level, format='%(asctime)s - %(levelname)s - %(message)s')
    return logging.getLogger(__name__)
