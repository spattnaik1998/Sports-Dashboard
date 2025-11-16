"""
Goalkeeper Analysis Page
"""

import streamlit as st


def render(data, loader, selected_season):
    """Render the goalkeeper analysis page"""
    st.markdown("## 🧤 Goalkeeper Analysis")
    st.info("This page will display goalkeeper-specific metrics. Coming in Feature 6!")
