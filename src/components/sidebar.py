"""Sidebar component"""

import streamlit as st


def render_sidebar(total_players, total_clubs, total_nations):
    """Render the sidebar navigation"""
    st.sidebar.title("⚽ FIFA Analytics")
    st.sidebar.markdown("---")
    
    analysis_mode = st.sidebar.radio(
        "🎯 Select Analysis Mode",
        ["🏠 Home", "🏟️ Club Analysis", "🌍 National Team Analysis", "🧍 Player Analysis"]
    )
    
    st.sidebar.markdown("---")
    st.sidebar.markdown("### 📊 Quick Stats")
    st.sidebar.metric("Total Players", f"{total_players:,}")
    st.sidebar.metric("Total Clubs", total_clubs)
    st.sidebar.metric("Total Nations", total_nations)
    
    return analysis_mode
