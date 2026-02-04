"""Club Analysis page"""

import streamlit as st
from src.data_loader import get_club_data
from src.components.metrics import render_club_metrics
from src.charts import create_pie_chart, create_bar_chart
from src.styles import get_top_player_html
from src.config import PLOTLY_CONFIG


def render_club_page(df):
    """Render the club analysis page"""
    st.title("🏟️ Club Analysis")
    
    # Club Search
    clubs = sorted(df['Club'].dropna().unique())
    default_idx = clubs.index('Real Madrid CF') if 'Real Madrid CF' in clubs else 0
    selected_club = st.selectbox("🔍 Search & Select Club", clubs, index=default_idx)
    
    if not selected_club:
        return
    
    club_df = get_club_data(df, selected_club)
    
    st.markdown(f"## {selected_club}")
    st.markdown("---")
    
    # Metrics
    render_club_metrics(club_df)
    
    st.markdown("---")
    
    # Charts Row
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("📊 Players by Position")
        pos_counts = club_df['Position_Category'].value_counts()
        fig = create_pie_chart(pos_counts.values, pos_counts.index)
        st.plotly_chart(fig, use_container_width=True, config=PLOTLY_CONFIG)
    
    with col2:
        st.subheader("🌍 Top Nationalities")
        nat_counts = club_df['Nationality'].value_counts().head(5)
        fig = create_bar_chart(nat_counts.index, nat_counts.values, 'Purples', '', 'Players')
        st.plotly_chart(fig, use_container_width=True, config=PLOTLY_CONFIG)
    
    # Top Players
    col1, col2 = st.columns(2)
    medals = ["🥇", "🥈", "🥉"]
    
    with col1:
        st.subheader("🏆 Top 3 by Rating")
        top3_rating = club_df.nlargest(3, 'Overall')[['Name', 'Overall', 'Preferred Positions']]
        for i, (_, player) in enumerate(top3_rating.iterrows()):
            st.markdown(
                get_top_player_html(medals[i], player['Name'], f"{player['Overall']} OVR"),
                unsafe_allow_html=True
            )
    
    with col2:
        st.subheader("💰 Top 3 by Value")
        top3_value = club_df.nlargest(3, 'Value_Numeric')[['Name', 'Value', 'Overall']]
        for i, (_, player) in enumerate(top3_value.iterrows()):
            st.markdown(
                get_top_player_html(medals[i], player['Name'], player['Value']),
                unsafe_allow_html=True
            )
    
    st.markdown("---")
    
    # Full Squad Table
    st.subheader("📋 Full Squad")
    display_cols = ['Name', 'Age', 'Nationality', 'Overall', 'Potential', 'Value', 'Wage', 'Preferred Positions']
    squad_df = club_df[display_cols].sort_values('Overall', ascending=False)
    st.dataframe(squad_df, use_container_width=True, hide_index=True)
    
    # Player Selection
    st.markdown("---")
    st.subheader("🔍 View Player Details")
    player_names = club_df['Name'].tolist()
    selected_player = st.selectbox("Select a player", player_names, key="club_player_select")
    
    if selected_player and st.button("View Player Card", key="club_view_btn"):
        st.session_state['selected_player'] = selected_player
        st.session_state['go_to_player'] = True
        st.rerun()
