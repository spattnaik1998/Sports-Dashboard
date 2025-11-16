"""
UEFA Champions League Analytics Dashboard
Main Streamlit Application
"""

import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from data_loader import UEFADataLoader
import config

# Page configuration
st.set_page_config(
    page_title=config.APP_TITLE,
    page_icon=config.APP_ICON,
    layout=config.PAGE_LAYOUT,
    initial_sidebar_state="expanded"
)


# Custom CSS for professional styling
def load_custom_css():
    """Load custom CSS for professional styling"""
    st.markdown("""
        <style>
        /* Main theme colors */
        :root {
            --primary-color: #034694;
            --secondary-color: #00B2A9;
            --background-color: #0E1117;
            --card-color: #1E2130;
        }

        /* Hide Streamlit branding */
        #MainMenu {visibility: hidden;}
        footer {visibility: hidden;}

        /* Custom header styling */
        .main-header {
            background: linear-gradient(135deg, #034694 0%, #00B2A9 100%);
            padding: 2rem;
            border-radius: 10px;
            margin-bottom: 2rem;
            box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);
        }

        .main-header h1 {
            color: white;
            margin: 0;
            font-size: 2.5rem;
            font-weight: 700;
        }

        .main-header p {
            color: rgba(255, 255, 255, 0.9);
            margin: 0.5rem 0 0 0;
            font-size: 1.1rem;
        }

        /* Metric cards */
        .metric-card {
            background: linear-gradient(135deg, #1E2130 0%, #2D3250 100%);
            padding: 1.5rem;
            border-radius: 10px;
            border-left: 4px solid var(--primary-color);
            box-shadow: 0 2px 4px rgba(0, 0, 0, 0.1);
            margin-bottom: 1rem;
        }

        .metric-card h3 {
            color: #00B2A9;
            margin: 0 0 0.5rem 0;
            font-size: 0.9rem;
            text-transform: uppercase;
            letter-spacing: 1px;
        }

        .metric-card .value {
            color: white;
            font-size: 2.5rem;
            font-weight: 700;
            margin: 0;
        }

        .metric-card .delta {
            color: #00D084;
            font-size: 0.9rem;
            margin-top: 0.5rem;
        }

        /* Sidebar styling */
        [data-testid="stSidebar"] {
            background-color: #1E2130;
        }

        [data-testid="stSidebar"] .css-1d391kg {
            padding-top: 2rem;
        }

        /* Navigation buttons */
        .nav-button {
            width: 100%;
            text-align: left;
            padding: 0.75rem 1rem;
            margin: 0.25rem 0;
            border-radius: 8px;
            border: none;
            background: transparent;
            color: white;
            font-size: 1rem;
            cursor: pointer;
            transition: all 0.3s ease;
        }

        .nav-button:hover {
            background: rgba(0, 178, 169, 0.1);
            border-left: 4px solid #00B2A9;
        }

        .nav-button.active {
            background: linear-gradient(90deg, rgba(3, 70, 148, 0.3) 0%, rgba(0, 178, 169, 0.1) 100%);
            border-left: 4px solid #00B2A9;
        }

        /* Chart containers */
        .chart-container {
            background: #1E2130;
            padding: 1.5rem;
            border-radius: 10px;
            margin: 1rem 0;
            box-shadow: 0 2px 4px rgba(0, 0, 0, 0.1);
        }

        /* Info boxes */
        .info-box {
            background: rgba(0, 178, 169, 0.1);
            border-left: 4px solid #00B2A9;
            padding: 1rem;
            border-radius: 5px;
            margin: 1rem 0;
        }

        .info-box p {
            margin: 0;
            color: #FAFAFA;
        }

        /* Table styling */
        .dataframe {
            font-size: 0.9rem;
        }

        .dataframe thead tr th {
            background-color: #034694 !important;
            color: white !important;
        }

        /* Season selector */
        .season-badge {
            display: inline-block;
            padding: 0.5rem 1rem;
            border-radius: 20px;
            background: linear-gradient(135deg, #034694 0%, #00B2A9 100%);
            color: white;
            font-weight: 600;
            margin: 0.5rem;
        }

        /* Tabs styling */
        .stTabs [data-baseweb="tab-list"] {
            gap: 8px;
        }

        .stTabs [data-baseweb="tab"] {
            background-color: #1E2130;
            border-radius: 8px 8px 0 0;
            padding: 10px 20px;
            color: white;
        }

        .stTabs [aria-selected="true"] {
            background: linear-gradient(135deg, #034694 0%, #00B2A9 100%);
        }

        /* Loading animation */
        .loading {
            text-align: center;
            padding: 2rem;
            color: #00B2A9;
        }
        </style>
    """, unsafe_allow_html=True)


@st.cache_resource
def load_data(season=None):
    """Load and cache the data"""
    loader = UEFADataLoader()
    data = loader.load_all_data(season)
    return data, loader


def render_header():
    """Render the main header"""
    st.markdown(f"""
        <div class="main-header">
            <h1>{config.APP_ICON} {config.APP_TITLE}</h1>
            <p>Comprehensive Analytics for UEFA Champions League Performance Data</p>
        </div>
    """, unsafe_allow_html=True)


def render_sidebar():
    """Render the sidebar navigation"""
    with st.sidebar:
        st.markdown("### Navigation")

        # Season selector
        st.markdown("---")
        st.markdown("#### Season Selection")

        season_option = st.radio(
            "Select Season:",
            options=["All Seasons", "2024", "2025"],
            index=0,
            key="season_selector"
        )

        # Map selection to season value
        season_map = {
            "All Seasons": None,
            "2024": 2024,
            "2025": 2025
        }
        selected_season = season_map[season_option]

        st.markdown("---")
        st.markdown("#### Analysis Sections")

        # Navigation
        selected_tab = st.radio(
            "Choose a section:",
            options=config.NAV_OPTIONS,
            index=0,
            key="nav_selection"
        )

        st.markdown("---")

        # Info section
        with st.expander("ℹ️ About"):
            st.markdown("""
                **UEFA Champions League Dashboard**

                This dashboard provides comprehensive analytics
                for UEFA Champions League player and team performance.

                **Features:**
                - Player statistics and rankings
                - Team performance analysis
                - Goalkeeper metrics
                - Match commentary analysis
                - Advanced statistical correlations

                **Data Coverage:**
                - Seasons: 2024, 2025
                - Updated regularly
            """)

        # Footer
        st.markdown("---")
        st.markdown(
            "<p style='text-align: center; color: #888; font-size: 0.8rem;'>"
            "Built with Streamlit<br>Data Analytics Dashboard</p>",
            unsafe_allow_html=True
        )

    return selected_tab, selected_season


def main():
    """Main application function"""

    # Load custom CSS
    load_custom_css()

    # Render header
    render_header()

    # Render sidebar and get navigation selection
    selected_tab, selected_season = render_sidebar()

    # Load data based on season selection
    with st.spinner("Loading data..."):
        data, loader = load_data(selected_season)

    # Store in session state
    st.session_state['data'] = data
    st.session_state['loader'] = loader
    st.session_state['selected_season'] = selected_season

    # Route to appropriate page based on selection
    if selected_tab == "🏠 Overview":
        from pages import overview
        overview.render(data, loader, selected_season)

    elif selected_tab == "👤 Player Statistics":
        from pages import player_stats
        player_stats.render(data, loader, selected_season)

    elif selected_tab == "🏆 Team Analysis":
        from pages import team_analysis
        team_analysis.render(data, loader, selected_season)

    elif selected_tab == "🧤 Goalkeeper Analysis":
        from pages import goalkeeper_analysis
        goalkeeper_analysis.render(data, loader, selected_season)

    elif selected_tab == "💬 Match Commentary":
        from pages import match_commentary
        match_commentary.render(data, loader, selected_season)

    elif selected_tab == "📊 Advanced Analytics":
        from pages import advanced_analytics
        advanced_analytics.render(data, loader, selected_season)


if __name__ == "__main__":
    main()
