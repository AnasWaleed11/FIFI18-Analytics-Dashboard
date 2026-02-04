"""Application configuration and constants"""

# Page Configuration
PAGE_CONFIG = {
    "page_title": "FIFA Player Analytics",
    "page_icon": "⚽",
    "layout": "wide",
    "initial_sidebar_state": "expanded"
}

# Position categories mapping
POSITION_MAPPING = {
    "GK": ["GK"],
    "DEF": ["CB", "LB", "RB", "LWB", "RWB"],
    "MID": ["CM", "CDM", "CAM", "LM", "RM"],
    "ATT": ["ST", "CF", "LW", "RW"]
}

# Attribute groups for player analysis
PACE_ATTRS = ['Acceleration', 'Sprint speed', 'Stamina', 'Strength', 'Jumping']
ATTACK_ATTRS = ['Finishing', 'Shot power', 'Long shots', 'Positioning', 'Volleys']
SKILL_ATTRS = ['Dribbling', 'Ball control', 'Short passing', 'Long passing', 'Vision']
GK_ATTRS = ['GK diving', 'GK handling', 'GK kicking', 'GK positioning', 'GK reflexes']

# Chart colors
COLORS = {
    "primary": "#667eea",
    "secondary": "#764ba2",
    "accent": "#f093fb",
    "success": "#10b981",
    "warning": "#f59e0b"
}

# Plotly config to disable chart interactions
PLOTLY_CONFIG = {
    'displayModeBar': False,
    'staticPlot': False,
    'doubleClick': False,
    'scrollZoom': False,
    'displaylogo': False,
    'modeBarButtonsToRemove': ['zoom', 'pan', 'select', 'lasso2d', 'zoomIn', 'zoomOut', 'autoScale', 'resetScale']
}
