"""
FIFA Player Analytics Dashboard
Main application entry point
"""

import streamlit as st
from src.config import PAGE_CONFIG
from src.styles import CUSTOM_CSS
from src.data_loader import load_data
from src.components.sidebar import render_sidebar
from src.pages.home import render_home_page
from src.pages.club_analysis import render_club_page
from src.pages.nation_analysis import render_nation_page
from src.pages.player_analysis import render_player_page


def main():
    # Page Configuration
    st.set_page_config(**PAGE_CONFIG)
    
    # Apply Custom CSS
    st.markdown(CUSTOM_CSS, unsafe_allow_html=True)
    
    # Load Data
    data = load_data()
    df = data['complete']
    
    # Render Sidebar
    analysis_mode = render_sidebar(
        total_players=len(df),
        total_clubs=df['Club'].nunique(),
        total_nations=df['Nationality'].nunique()
    )
    
    # Route to appropriate page
    if analysis_mode == "🏠 Home":
        render_home_page(df)
    
    elif analysis_mode == "🏟️ Club Analysis":
        render_club_page(df)
    
    elif analysis_mode == "🌍 National Team Analysis":
        render_nation_page(df)
    
    elif analysis_mode == "🧍 Player Analysis":
        render_player_page(df)
    
    # Footer
    st.markdown("---")
    st.markdown("""
    <div class="footer">
        ⚽ FIFA Player Analytics Dashboard | Built with Streamlit & Plotly
    </div>
    """, unsafe_allow_html=True)


if __name__ == "__main__":
    main()
