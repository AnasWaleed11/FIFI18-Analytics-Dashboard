"""Data loading and preprocessing functions"""

import pandas as pd
import streamlit as st
from pathlib import Path
from src.config import POSITION_MAPPING

# Get the project root directory
PROJECT_ROOT = Path(__file__).parent.parent


def clean_currency(x):
    """Convert currency string to numeric value"""
    if pd.isna(x):
        return 0
    x = str(x).replace('€', '').replace(',', '')
    if 'M' in x:
        return float(x.replace('M', '')) * 1_000_000
    elif 'K' in x:
        return float(x.replace('K', '')) * 1_000
    try:
        return float(x)
    except:
        return 0


def get_position_category(positions):
    """Categorize player position into GK/DEF/MID/ATT"""
    if pd.isna(positions):
        return 'Unknown'
    positions = str(positions).upper()
    
    for category, pos_list in POSITION_MAPPING.items():
        if any(pos in positions for pos in pos_list):
            return category
    return 'Unknown'


@st.cache_data
def load_data():
    """Load and preprocess all data files"""
    # Load the main dataset
    complete_df = pd.read_csv(PROJECT_ROOT / 'CompleteDataset.csv')
    
    # Create separate dataframes for compatibility
    personal_df = complete_df[['Name', 'Age', 'Photo', 'Nationality', 'Flag', 'Overall', 'Potential', 'Club', 'Club Logo', 'Value', 'Wage']].copy()
    
    # Get attribute columns (all numeric stats)
    attr_cols = ['Acceleration', 'Aggression', 'Agility', 'Balance', 'Ball control', 'Composure', 
                 'Crossing', 'Curve', 'Dribbling', 'Finishing', 'Free kick accuracy', 'GK diving', 
                 'GK handling', 'GK kicking', 'GK positioning', 'GK reflexes', 'Heading accuracy', 
                 'Interceptions', 'Jumping', 'Long passing', 'Long shots', 'Marking', 'Penalties', 
                 'Positioning', 'Reactions', 'Short passing', 'Shot power', 'Sliding tackle', 
                 'Sprint speed', 'Stamina', 'Standing tackle', 'Strength', 'Vision', 'Volleys']
    attributes_df = complete_df[['Name'] + attr_cols].copy()
    
    # Get position columns
    pos_cols = [col for col in complete_df.columns if col in ['CAM', 'CB', 'CDM', 'CF', 'CM', 'LAM', 'LB', 'LCB', 'LCM', 'LDM', 'LF', 'LM', 'LS', 'LW', 'LWB', 'RAM', 'RB', 'RCB', 'RCM', 'RDM', 'RF', 'RM', 'RS', 'RW', 'RWB', 'ST']]
    positions_df = complete_df[['Name', 'Preferred Positions'] + pos_cols].copy()
    
    # Clean currency columns
    complete_df['Value_Numeric'] = complete_df['Value'].apply(clean_currency)
    complete_df['Wage_Numeric'] = complete_df['Wage'].apply(clean_currency)
    
    # Add position category
    complete_df['Position_Category'] = complete_df['Preferred Positions'].apply(get_position_category)
    
    return {
        'complete': complete_df,
        'personal': personal_df,
        'attributes': attributes_df,
        'positions': positions_df
    }


def get_club_data(df, club_name):
    """Filter data for a specific club"""
    return df[df['Club'] == club_name]


def get_nation_data(df, nation_name):
    """Filter data for a specific nation"""
    return df[df['Nationality'] == nation_name]


def get_player_data(df, player_name):
    """Get data for a specific player"""
    player_df = df[df['Name'] == player_name]
    if len(player_df) > 0:
        return player_df.iloc[0]
    return None
