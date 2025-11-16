"""
Configuration file for UEFA Champions League Dashboard
"""

# App Configuration
APP_TITLE = "UEFA Champions League Analytics Dashboard"
APP_ICON = "⚽"
PAGE_LAYOUT = "wide"

# Color Scheme (Professional UEFA-inspired colors)
PRIMARY_COLOR = "#034694"  # UEFA Blue
SECONDARY_COLOR = "#00B2A9"  # Teal accent
BACKGROUND_COLOR = "#0E1117"
CARD_COLOR = "#1E2130"
TEXT_COLOR = "#FAFAFA"
SUCCESS_COLOR = "#00D084"
WARNING_COLOR = "#FFC107"
DANGER_COLOR = "#FF4B4B"

# Chart Configuration
CHART_COLORS = [
    '#034694',  # UEFA Blue
    '#00B2A9',  # Teal
    '#FFC107',  # Gold
    '#FF4B4B',  # Red
    '#00D084',  # Green
    '#9C27B0',  # Purple
    '#FF6F00',  # Orange
    '#00BCD4',  # Cyan
]

# Navigation Options
NAV_OPTIONS = [
    "🏠 Overview",
    "👤 Player Statistics",
    "🏆 Team Analysis",
    "🧤 Goalkeeper Analysis",
    "💬 Match Commentary",
    "📊 Advanced Analytics"
]

# Metrics Display Configuration
METRIC_CONFIGS = {
    'goals': {
        'label': 'Total Goals',
        'icon': '⚽',
        'color': SUCCESS_COLOR
    },
    'assists': {
        'label': 'Total Assists',
        'icon': '🎯',
        'color': SECONDARY_COLOR
    },
    'players': {
        'label': 'Total Players',
        'icon': '👥',
        'color': PRIMARY_COLOR
    },
    'teams': {
        'label': 'Total Teams',
        'icon': '🏆',
        'color': WARNING_COLOR
    },
    'matches': {
        'label': 'Total Matches',
        'icon': '📅',
        'color': '#9C27B0'
    }
}

# Table Configuration
DEFAULT_PAGE_SIZE = 10
MAX_TABLE_HEIGHT = 400

# Chart Configuration
DEFAULT_CHART_HEIGHT = 500
DEFAULT_CHART_WIDTH = 800
