"""Player Analysis page - FIFA Card Style"""

import streamlit as st
from src.data_loader import get_player_data
from src.charts import create_radar_chart, create_attributes_bar, create_position_ratings_chart
from src.styles import get_fifa_card_html, get_player_info_html
from src.utils import clean_stat_value
from src.config import PACE_ATTRS, ATTACK_ATTRS, SKILL_ATTRS, GK_ATTRS, PLOTLY_CONFIG


def render_attribute_progress(player_data, attrs, title):
    """Render attribute progress bars"""
    st.markdown(f"### {title}")
    for attr in attrs:
        val = player_data.get(attr, 0)
        progress_val = min(int(clean_stat_value(val)), 100)
        st.progress(progress_val, text=f"{attr}: {val}")


def render_player_page(df):
    """Render the player analysis page"""
    st.title("🧍 Player Analysis")
    
    # Player Search
    players = df['Name'].tolist()
    default_player = st.session_state.get('selected_player', 'Cristiano Ronaldo')
    if default_player not in players:
        default_player = players[0]
    
    default_idx = players.index(default_player) if default_player in players else 0
    selected_player = st.selectbox("🔍 Search & Select Player", players, index=default_idx)
    
    if not selected_player:
        return
    
    player_data = get_player_data(df, selected_player)
    if player_data is None:
        st.error("Player not found")
        return
    
    is_gk = 'GK' in str(player_data.get('Preferred Positions', ''))
    
    st.markdown("---")
    
    # FIFA Card Layout
    col1, col2, col3 = st.columns([1, 1.5, 1.5])
    
    with col1:
        # FIFA Card with player photo
        st.markdown(
            get_fifa_card_html(
                player_data['Name'],
                player_data['Overall'],
                player_data['Potential'],
                player_data['Age'],
                player_data.get('Preferred Positions', 'N/A'),
                player_data.get('Photo', None)
            ),
            unsafe_allow_html=True
        )
        
        st.markdown("<br>", unsafe_allow_html=True)
        
        # Player Info with flag and club logo
        st.markdown(
            get_player_info_html(
                player_data['Nationality'],
                player_data['Club'],
                player_data['Value'],
                player_data['Wage'],
                player_data.get('Flag', None),
                player_data.get('Club Logo', None)
            ),
            unsafe_allow_html=True
        )
    
    with col2:
        st.subheader("📊 Attributes Radar")
        radar_fig = create_radar_chart(player_data.to_dict(), is_gk)
        st.plotly_chart(radar_fig, use_container_width=True, config=PLOTLY_CONFIG)
    
    with col3:
        st.subheader("📈 Main Stats")
        bar_fig = create_attributes_bar(player_data.to_dict())
        st.plotly_chart(bar_fig, use_container_width=True, config=PLOTLY_CONFIG)
    
    st.markdown("---")
    
    # Detailed Attributes
    st.subheader("📋 Detailed Attributes")
    
    if is_gk:
        col1, col2 = st.columns(2)
        with col1:
            render_attribute_progress(player_data, GK_ATTRS, "🧤 Goalkeeping")
    else:
        col1, col2, col3 = st.columns(3)
        with col1:
            render_attribute_progress(player_data, PACE_ATTRS, "⚡ Pace & Physical")
        with col2:
            render_attribute_progress(player_data, ATTACK_ATTRS, "🎯 Attacking")
        with col3:
            render_attribute_progress(player_data, SKILL_ATTRS, "🎨 Skills")
    
    st.markdown("---")
    
    # Position Ratings
    st.subheader("🎮 Position Ratings")
    pos_fig = create_position_ratings_chart(player_data)
    if pos_fig:
        st.plotly_chart(pos_fig, use_container_width=True, config=PLOTLY_CONFIG)
    
    # Quick Links
    st.markdown("---")
    col1, col2 = st.columns(2)
    with col1:
        if st.button(f"🏟️ View {player_data['Club']} Squad"):
            st.session_state['selected_club'] = player_data['Club']
            st.rerun()
    with col2:
        if st.button(f"🌍 View {player_data['Nationality']} Players"):
            st.session_state['selected_nation'] = player_data['Nationality']
            st.rerun()
