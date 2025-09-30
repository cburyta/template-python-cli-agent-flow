"""Configuration management for calc."""

import logging
from enum import Enum
from typing import Optional

from pydantic_settings import BaseSettings


class LogLevel(str, Enum):
    """Log level enumeration."""

    DEBUG = "DEBUG"
    INFO = "INFO"
    WARNING = "WARNING"
    ERROR = "ERROR"
    CRITICAL = "CRITICAL"


class Config(BaseSettings):
    """Application configuration."""

    environment: str = "development"
    log_level: LogLevel = LogLevel.INFO

    class Config:
        env_file = ".env"
        case_sensitive = False


# Global config instance
app_config = Config()
