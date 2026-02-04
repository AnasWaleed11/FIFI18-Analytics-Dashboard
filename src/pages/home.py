"""Home page"""

import streamlit as st
from src.utils import format_value
from src.charts import create_pie_chart, create_bar_chart, create_histogram
from src.config import PLOTLY_CONFIG


def render_home_page(df):
    """Render the home dashboard page"""
    st.title("⚽ FIFA Player Analytics Dashboard")
    st.markdown("### Welcome to the Ultimate Football Data Explorer!")
    
    # Key Metrics
    col1, col2, col3, col4 = st.columns(4)
    with col1:
        st.metric("👥 Total Players", f"{len(df):,}")
    with col2:
        st.metric("🏟️ Total Clubs", df['Club'].nunique())
    with col3:
        st.metric("🌍 Nations", df['Nationality'].nunique())
    with col4:
        total_value = df['Value_Numeric'].sum()
        st.metric("💰 Total Value", format_value(total_value))
    
    st.markdown("---")
    
    # Top Players Tables
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("🏆 Top 10 Players by Rating")
        top_players = df.nlargest(10, 'Overall')[['Name', 'Overall', 'Club', 'Nationality']]
        st.dataframe(top_players, use_container_width=True, hide_index=True)
    
    with col2:
        st.subheader("💰 Top 10 Players by Value")
        top_value = df.nlargest(10, 'Value_Numeric')[['Name', 'Value', 'Club', 'Overall']]
        st.dataframe(top_value, use_container_width=True, hide_index=True)
    
    st.markdown("---")
    
    # Charts
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("📊 Players by Position")
        pos_counts = df['Position_Category'].value_counts()
        fig = create_pie_chart(pos_counts.values, pos_counts.index)
        st.plotly_chart(fig, use_container_width=True, config=PLOTLY_CONFIG)
    
    with col2:
        st.subheader("🌍 Top 10 Nations by Player Count")
        nation_counts = df['Nationality'].value_counts().head(10)
        fig = create_bar_chart(nation_counts.index, nation_counts.values, 'Blues', '', 'Players')
        st.plotly_chart(fig, use_container_width=True, config=PLOTLY_CONFIG)
    
    # Age Distribution
    st.subheader("📈 Age Distribution")
    fig = create_histogram(df, 'Age', 30)
    st.plotly_chart(fig, use_container_width=True, config=PLOTLY_CONFIG)
