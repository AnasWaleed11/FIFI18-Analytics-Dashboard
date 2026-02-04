"""Chart creation functions using Plotly"""

import plotly.express as px
import plotly.graph_objects as go
from src.utils import clean_stat_value
from src.config import COLORS


def create_radar_chart(player_data, is_gk=False):
    """Create radar chart for player attributes"""
    if is_gk:
        categories = ['GK diving', 'GK handling', 'GK kicking', 'GK positioning', 'GK reflexes']
        labels = ['Diving', 'Handling', 'Kicking', 'Positioning', 'Reflexes']
    else:
        categories = ['Acceleration', 'Finishing', 'Short passing', 'Dribbling', 'Strength', 'Stamina']
        labels = categories
    
    values = [clean_stat_value(player_data.get(cat, 0)) for cat in categories]
    
    fig = go.Figure()
    fig.add_trace(go.Scatterpolar(
        r=values + [values[0]],
        theta=labels + [labels[0]],
        fill='toself',
        fillcolor=f'rgba(102, 126, 234, 0.5)',
        line=dict(color=COLORS['primary'], width=2),
        name='Attributes'
    ))
    
    fig.update_layout(
        polar=dict(
            radialaxis=dict(visible=True, range=[0, 100]),
            bgcolor='rgba(0,0,0,0)'
        ),
        showlegend=False,
        paper_bgcolor='rgba(0,0,0,0)',
        plot_bgcolor='rgba(0,0,0,0)',
        font=dict(color='white'),
        margin=dict(l=40, r=40, t=40, b=40),
        dragmode=False
    )
    fig.update_xaxes(fixedrange=True)
    fig.update_yaxes(fixedrange=True)
    return fig


def create_attributes_bar(player_data):
    """Create bar chart for main attributes"""
    attrs = {
        'Pace': (clean_stat_value(player_data.get('Acceleration', 0)) + 
                 clean_stat_value(player_data.get('Sprint speed', 0))) / 2,
        'Shooting': clean_stat_value(player_data.get('Finishing', 0)),
        'Passing': clean_stat_value(player_data.get('Short passing', 0)),
        'Dribbling': clean_stat_value(player_data.get('Dribbling', 0)),
        'Defending': clean_stat_value(player_data.get('Standing tackle', 0)),
        'Physical': clean_stat_value(player_data.get('Strength', 0))
    }
    
    fig = px.bar(
        x=list(attrs.keys()),
        y=list(attrs.values()),
        color=list(attrs.values()),
        color_continuous_scale='Viridis'
    )
    fig.update_layout(
        xaxis_title="",
        yaxis_title="Rating",
        yaxis_range=[0, 100],
        showlegend=False,
        coloraxis_showscale=False,
        dragmode=False
    )
    fig.update_xaxes(fixedrange=True)
    fig.update_yaxes(fixedrange=True)
    return fig


def create_pie_chart(data, names, title=None):
    """Create a pie chart"""
    fig = px.pie(
        values=data,
        names=names,
        color_discrete_sequence=px.colors.qualitative.Set2
    )
    fig.update_layout(dragmode=False)
    if title:
        fig.update_layout(title=title)
    return fig


def create_bar_chart(x, y, color_scale='Blues', x_title="", y_title=""):
    """Create a bar chart"""
    fig = px.bar(
        x=x, y=y,
        color=y,
        color_continuous_scale=color_scale
    )
    fig.update_layout(
        xaxis_title=x_title,
        yaxis_title=y_title,
        showlegend=False,
        coloraxis_showscale=False,
        dragmode=False
    )
    fig.update_xaxes(fixedrange=True)
    fig.update_yaxes(fixedrange=True)
    return fig


def create_histogram(df, column, nbins=30, title=None):
    """Create a histogram"""
    fig = px.histogram(
        df, x=column, nbins=nbins,
        color_discrete_sequence=[COLORS['primary']]
    )
    fig.update_layout(
        xaxis_title=column,
        yaxis_title="Count",
        dragmode=False
    )
    fig.update_xaxes(fixedrange=True)
    fig.update_yaxes(fixedrange=True)
    if title:
        fig.update_layout(title=title)
    return fig


def create_position_ratings_chart(player_data):
    """Create position ratings bar chart"""
    position_cols = ['ST', 'CF', 'CAM', 'CM', 'CDM', 'CB', 'LW', 'RW', 'LM', 'RM', 'LB', 'RB']
    pos_ratings = {}
    
    for pos in position_cols:
        if pos in player_data.index:
            val = player_data[pos]
            if pd.notna(val):
                try:
                    pos_ratings[pos] = float(val)
                except:
                    pass
    
    if not pos_ratings:
        return None
    
    fig = px.bar(
        x=list(pos_ratings.keys()),
        y=list(pos_ratings.values()),
        color=list(pos_ratings.values()),
        color_continuous_scale='RdYlGn',
        range_color=[40, 95]
    )
    fig.update_layout(
        xaxis_title="Position",
        yaxis_title="Rating",
        yaxis_range=[0, 100],
        showlegend=False,
        dragmode=False
    )
    fig.update_xaxes(fixedrange=True)
    fig.update_yaxes(fixedrange=True)
    return fig


# Need pandas for position ratings
import pandas as pd
