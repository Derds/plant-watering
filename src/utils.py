"""
Plant Care CLI - Utility functions
"""

from datetime import datetime, timedelta
from typing import Optional


def parse_date(date_str: str) -> datetime:
    """Parse date string to datetime object."""
    return datetime.fromisoformat(date_str)


def format_date(dt: datetime) -> str:
    """Format datetime to ISO date string."""
    return dt.date().isoformat()


def days_since(date_str: str) -> int:
    """Calculate days since a given date."""
    past_date = parse_date(date_str)
    today = datetime.now()
    return (today - past_date).days


def days_until(date_str: str) -> int:
    """Calculate days until a given date."""
    future_date = parse_date(date_str)
    today = datetime.now()
    return (future_date - today).days


def next_watering_date(last_watered: str, frequency: int) -> str:
    """Calculate next watering date."""
    last = parse_date(last_watered)
    next_date = last + timedelta(days=frequency)
    return format_date(next_date)


def is_due_soon(last_date: str, frequency: int, days_ahead: int = 2) -> bool:
    """Check if task is due within the specified days ahead."""
    next_date = next_watering_date(last_date, frequency)
    days = days_until(next_date)
    return days <= days_ahead


def is_overdue(last_date: str, frequency: int) -> bool:
    """Check if task is overdue."""
    next_date = next_watering_date(last_date, frequency)
    days = days_until(next_date)
    return days < 0


def format_days_message(days: int) -> str:
    """Format a human-readable message about days."""
    if days < 0:
        return f"overdue by {abs(days)} day(s)"
    elif days == 0:
        return "today"
    elif days == 1:
        return "tomorrow"
    else:
        return f"in {days} day(s)"
