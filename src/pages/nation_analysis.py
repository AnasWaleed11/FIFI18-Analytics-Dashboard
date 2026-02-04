"""National Team Analysis page"""

import streamlit as st
from src.data_loader import get_nation_data
from src.components.metrics import render_nation_metrics
from src.charts import create_pie_chart, create_bar_chart, create_histogram
from src.styles import get_top_player_html
from src.config import PLOTLY_CONFIG


def render_nation_page(df):
    """Render the national team analysis page"""
    st.title("🌍 National Team Analysis")
    
    # Nation Search
    nations = sorted(df['Nationality'].dropna().unique())
    default_idx = nations.index('Spain') if 'Spain' in nations else 0
    selected_nation = st.selectbox("🔍 Search & Select Nation", nations, index=default_idx)
    
    if not selected_nation:
        return
    
    nation_df = get_nation_data(df, selected_nation)
    
    st.markdown(f"## 🌍 {selected_nation}")
    st.markdown("---")
    
    # Metrics
    render_nation_metrics(nation_df)
    
    st.markdown("---")
    
    # Charts Row
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("📊 Players by Position")
        pos_counts = nation_df['Position_Category'].value_counts()
        fig = create_pie_chart(pos_counts.values, pos_counts.index)
        st.plotly_chart(fig, use_container_width=True, config=PLOTLY_CONFIG)
    
    with col2:
        st.subheader("🏟️ Top Clubs")
        club_counts = nation_df['Club'].value_counts().head(5)
        fig = create_bar_chart(club_counts.index, club_counts.values, 'Greens', '', 'Players')
        st.plotly_chart(fig, use_container_width=True, config=PLOTLY_CONFIG)
    
    # Top Players
    col1, col2 = st.columns(2)
    medals = ["🥇", "🥈", "🥉"]
    
    with col1:
        st.subheader("🏆 Top 3 by Rating")
        top3_rating = nation_df.nlargest(3, 'Overall')[['Name', 'Overall', 'Club']]
        for i, (_, player) in enumerate(top3_rating.iterrows()):
            st.markdown(
                get_top_player_html(medals[i], player['Name'], f"{player['Overall']} OVR", player['Club']),
                unsafe_allow_html=True
            )
    
    with col2:
        st.subheader("💰 Top 3 by Value")
        top3_value = nation_df.nlargest(3, 'Value_Numeric')[['Name', 'Value', 'Club']]
        for i, (_, player) in enumerate(top3_value.iterrows()):
            st.markdown(
                get_top_player_html(medals[i], player['Name'], player['Value'], player['Club']),
                unsafe_allow_html=True
            )
    
    st.markdown("---")
    
    # Rating Distribution
    st.subheader("📈 Rating Distribution")
    fig = create_histogram(nation_df, 'Overall', 20)
    st.plotly_chart(fig, use_container_width=True, config=PLOTLY_CONFIG)
    
    # Full Player Table
    st.subheader("📋 All Players")
    display_cols = ['Name', 'Age', 'Club', 'Overall', 'Potential', 'Value', 'Preferred Positions']
    squad_df = nation_df[display_cols].sort_values('Overall', ascending=False)
    st.dataframe(squad_df, use_container_width=True, hide_index=True)
    
    # Player Selection
    st.markdown("---")
    st.subheader("🔍 View Player Details")
    player_names = nation_df['Name'].tolist()
    selected_player = st.selectbox("Select a player", player_names, key="nation_player_select")
    
    if selected_player and st.button("View Player Card", key="nation_view_btn"):
        st.session_state['selected_player'] = selected_player
        st.session_state['go_to_player'] = True
        st.rerun()
