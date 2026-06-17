from datetime import datetime
import pytz
from typing import Dict, List


class DigitalClock:
    """A digital clock that displays time in multiple timezones"""
    
    # Common timezones
    DEFAULT_TIMEZONES = {
        'UTC': 'Etc/UTC',
        'EST': 'US/Eastern',
        'CST': 'US/Central',
        'MST': 'US/Mountain',
        'PST': 'US/Pacific',
        'GMT': 'Europe/London',
        'CET': 'Europe/Paris',
        'IST': 'Asia/Kolkata',
        'JST': 'Asia/Tokyo',
        'AEST': 'Australia/Sydney',
        'SGT': 'Asia/Singapore',
        'HKT': 'Asia/Hong_Kong',
    }
    
    def __init__(self, timezones: Dict[str, str] = None):
        """
        Initialize the clock with timezones
        
        Args:
            timezones: Dictionary of timezone aliases and pytz timezone names
                      If None, uses DEFAULT_TIMEZONES
        """
        self.timezones = timezones or self.DEFAULT_TIMEZONES
    
    def get_current_time(self, timezone_name: str = 'UTC') -> datetime:
        """
        Get current time in specified timezone
        
        Args:
            timezone_name: Timezone name (pytz format)
        
        Returns:
            datetime object in the specified timezone
        """
        try:
            tz = pytz.timezone(timezone_name)
            return datetime.now(tz)
        except pytz.exceptions.UnknownTimeZoneError:
            print(f"Unknown timezone: {timezone_name}")
            return None
    
    def get_time_by_alias(self, alias: str) -> datetime:
        """
        Get current time by timezone alias
        
        Args:
            alias: Timezone alias (e.g., 'PST', 'JST')
        
        Returns:
            datetime object in the specified timezone
        """
        if alias not in self.timezones:
            print(f"Unknown alias: {alias}. Available: {list(self.timezones.keys())}")
            return None
        
        timezone_name = self.timezones[alias]
        return self.get_current_time(timezone_name)
    
    def get_all_times(self) -> Dict[str, str]:
        """
        Get current time in all configured timezones
        
        Returns:
            Dictionary with timezone aliases as keys and formatted time strings as values
        """
        times = {}
        for alias, timezone_name in self.timezones.items():
            dt = self.get_current_time(timezone_name)
            if dt:
                times[alias] = dt.strftime('%Y-%m-%d %H:%M:%S %Z')
        return times
    
    def format_time(self, dt: datetime, format_str: str = '%H:%M:%S') -> str:
        """
        Format a datetime object as a string
        
        Args:
            dt: datetime object
            format_str: strftime format string
        
        Returns:
            Formatted time string
        """
        if dt:
            return dt.strftime(format_str)
        return None
    
    def get_time_difference(self, alias1: str, alias2: str) -> int:
        """
        Get time difference in hours between two timezones
        
        Args:
            alias1: First timezone alias
            alias2: Second timezone alias
        
        Returns:
            Time difference in hours (positive if alias2 is ahead)
        """
        time1 = self.get_time_by_alias(alias1)
        time2 = self.get_time_by_alias(alias2)
        
        if time1 and time2:
            offset1 = time1.utcoffset().total_seconds() / 3600
            offset2 = time2.utcoffset().total_seconds() / 3600
            return int(offset2 - offset1)
        return None
    
    def add_timezone(self, alias: str, timezone_name: str) -> bool:
        """
        Add a new timezone to the clock
        
        Args:
            alias: Timezone alias
            timezone_name: Pytz timezone name
        
        Returns:
            True if added successfully, False otherwise
        """
        try:
            pytz.timezone(timezone_name)
            self.timezones[alias] = timezone_name
            return True
        except pytz.exceptions.UnknownTimeZoneError:
            print(f"Invalid timezone: {timezone_name}")
            return False
    
    def remove_timezone(self, alias: str) -> bool:
        """
        Remove a timezone from the clock
        
        Args:
            alias: Timezone alias to remove
        
        Returns:
            True if removed successfully, False if not found
        """
        if alias in self.timezones:
            del self.timezones[alias]
            return True
        print(f"Timezone alias not found: {alias}")
        return False
    
    def list_timezones(self) -> List[str]:
        """
        List all available timezones
        
        Returns:
            List of all pytz timezone names
        """
        return pytz.all_timezones
    
    def display_clock(self) -> str:
        """
        Display formatted clock for all timezones
        
        Returns:
            Formatted string showing all timezone times
        """
        output = "\n" + "="*60 + "\n"
        output += "DIGITAL CLOCK - ALL TIMEZONES\n"
        output += "="*60 + "\n"
        
        times = self.get_all_times()
        for alias in sorted(times.keys()):
            output += f"{alias:6} | {times[alias]}\n"
        
        output += "="*60 + "\n"
        return output
    
    def display_time_by_alias(self, alias: str) -> str:
        """
        Display time for a specific timezone by alias
        
        Args:
            alias: Timezone alias
        
        Returns:
            Formatted string showing the time
        """
        dt = self.get_time_by_alias(alias)
        if dt:
            timezone_name = self.timezones[alias]
            return f"{alias}: {dt.strftime('%Y-%m-%d %H:%M:%S %Z (UTC%z)')}"
        return f"Invalid timezone alias: {alias}"


# Example usage
if __name__ == "__main__":
    # Create a clock instance
    clock = DigitalClock()
    
    # Display all times
    print(clock.display_clock())
    
    # Display specific timezone
    print("\nSpecific Timezone:")
    print(clock.display_time_by_alias('PST'))
    print(clock.display_time_by_alias('JST'))
    
    # Get time difference
    print("\nTime Differences:")
    diff = clock.get_time_difference('UTC', 'PST')
    print(f"PST is {abs(diff)} hours {'ahead' if diff > 0 else 'behind'} of UTC")
    
    # Add custom timezone
    print("\nAdding Custom Timezone:")
    clock.add_timezone('CUSTOM', 'Asia/Dubai')
    print(clock.display_time_by_alias('CUSTOM'))
    
    # List all available pytz timezones (first 5)
    print("\nAvailable Timezones (first 5):")
    all_tz = clock.list_timezones()
    for tz in all_tz[:5]:
        print(f"  - {tz}")
