"""Metrics display components"""

import streamlit as st
from src.utils import format_value


def render_metrics_row(metrics_dict):
    """Render a row of metrics"""
    cols = st.columns(len(metrics_dict))
    for col, (label, value) in zip(cols, metrics_dict.items()):
        with col:
            st.metric(label, value)


def render_club_metrics(club_df):
    """Render club-specific metrics"""
    metrics = {
        "👥 Total Players": len(club_df),
        "💰 Total Value": format_value(club_df['Value_Numeric'].sum()),
        "⭐ Avg Rating": f"{club_df['Overall'].mean():.1f}",
        "💵 Total Wages": format_value(club_df['Wage_Numeric'].sum())
    }
    render_metrics_row(metrics)


def render_nation_metrics(nation_df):
    """Render nation-specific metrics"""
    metrics = {
        "👥 Total Players": len(nation_df),
        "💰 Total Value": format_value(nation_df['Value_Numeric'].sum()),
        "⭐ Avg Rating": f"{nation_df['Overall'].mean():.1f}",
        "🏆 Top Rating": nation_df['Overall'].max()
    }
    render_metrics_row(metrics)
