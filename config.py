"""
Advanced Configuration for Timetable Generator
Customize scheduling rules, constraints, and output options
"""

# Scheduling Configuration
SCHEDULING_CONFIG = {
    'num_periods': 6,
    'days': ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday'],
    'break_periods': [3],  # Period 3 is break (no subject scheduled)
    'break_subject': 'BREAK',
    'period_duration': '45 min',
    'start_time': '09:00 AM',
}

# Color Scheme Configuration
COLOR_SCHEME = {
    'header_fill': "366092",  # Dark blue
    'header_font': "FFFFFF",  # White
    'day_header_fill': "B4C7E7",  # Light blue
    'subject_fill': "E2EFDA",  # Light green
    'break_fill': "FFF2CC",  # Light yellow
    'border_color': "000000",  # Black
}

# Font Sizes
FONT_CONFIG = {
    'title_size': 14,
    'header_size': 11,
    'subject_size': 10,
}

# Column and Row Sizes
SIZE_CONFIG = {
    'day_column_width': 15,
    'period_column_width': 20,
    'header_row_height': 20,
    'subject_row_height': 40,
}

# Constraints and Rules
CONSTRAINTS = {
    'max_periods_per_staff': 30,  # Maximum periods per week
    'max_consecutive_periods': 3,  # Max consecutive periods without break
    'avoid_same_staff_days': True,  # Don't repeat same staff multiple times on same day
}

# Scheduling Algorithm
SCHEDULING_ALGORITHM = {
    'method': 'round_robin',  # Options: 'round_robin', 'balanced', 'random'
    'distribute_staff': True,  # Distribute staff load evenly
}
