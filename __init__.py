"""Multi-utility toolkit package."""

from .datetime_tools import (
    current_datetime, date_difference, format_date,
    stopwatch, countdown_timer
)
from .math_tools import factorial, compound_interest, trigonometry, area
from .random_tools import random_number, random_list, random_password, random_otp
from .uuid_tools import generate_uuid
from .file_tools import create_file, write_file, read_file, append_file

__all__ = [
    "current_datetime", "date_difference", "format_date",
    "stopwatch", "countdown_timer", "factorial", "compound_interest",
    "trigonometry", "area", "random_number", "random_list",
    "random_password", "random_otp", "generate_uuid",
    "create_file", "write_file", "read_file", "append_file"
]
