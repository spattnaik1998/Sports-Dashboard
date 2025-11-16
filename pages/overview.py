"""
Overview Page - Dashboard home with key metrics
"""

import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import config


def render(data, loader, selected_season):
    """
    Render the overview page

    Args:
        data: Dictionary containing all dataframes
        loader: UEFADataLoader instance
        selected_season: Selected season (2024, 2025, or None for all)
    """

    st.markdown("## 📊 Dashboard Overview")

    # Check if data is available
    if data['final'].empty:
        st.warning("No data available for the selected season.")
        return

    # Display season info
    season_text = f"Season {selected_season}" if selected_season else "All Seasons"
    st.markdown(f"<div class='info-box'><p><strong>Viewing:</strong> {season_text}</p></div>",
                unsafe_allow_html=True)

    # Key Metrics Row
    st.markdown("### 📈 Key Metrics")

    df = data['final']

    col1, col2, col3, col4, col5 = st.columns(5)

    with col1:
        total_players = df['athleteId'].nunique()
        st.metric(
            label="👥 Total Players",
            value=f"{total_players:,}",
            delta=None
        )

    with col2:
        total_teams = df['name'].nunique()
        st.metric(
            label="🏆 Total Teams",
            value=f"{total_teams}",
            delta=None
        )

    with col3:
        total_goals = df['totalGoals_value'].sum()
        st.metric(
            label="⚽ Total Goals",
            value=f"{total_goals:,}",
            delta=None
        )

    with col4:
        total_assists = df['goalAssists_value'].sum()
        st.metric(
            label="🎯 Total Assists",
            value=f"{total_assists:,}",
            delta=None
        )

    with col5:
        total_matches = df['appearances_value'].sum()
        st.metric(
            label="📅 Total Appearances",
            value=f"{total_matches:,}",
            delta=None
        )

    st.markdown("---")

    # Two column layout for visualizations
    col1, col2 = st.columns(2)

    with col1:
        st.markdown("### 🏅 Top 10 Goal Scorers")

        top_scorers = df.nlargest(10, 'totalGoals_value')[['fullName', 'name', 'totalGoals_value']].copy()
        top_scorers.columns = ['Player', 'Team', 'Goals']

        fig = px.bar(
            top_scorers,
            x='Goals',
            y='Player',
            orientation='h',
            color='Goals',
            color_continuous_scale='Blues',
            text='Goals'
        )

        fig.update_layout(
            plot_bgcolor='rgba(0,0,0,0)',
            paper_bgcolor='rgba(0,0,0,0)',
            font=dict(color='white'),
            showlegend=False,
            height=400,
            margin=dict(l=0, r=0, t=30, b=0)
        )

        fig.update_traces(textposition='outside')
        fig.update_yaxes(categoryorder='total ascending')

        st.plotly_chart(fig, use_container_width=True)

    with col2:
        st.markdown("### 🎯 Top 10 Assist Providers")

        top_assists = df.nlargest(10, 'goalAssists_value')[['fullName', 'name', 'goalAssists_value']].copy()
        top_assists.columns = ['Player', 'Team', 'Assists']

        fig = px.bar(
            top_assists,
            x='Assists',
            y='Player',
            orientation='h',
            color='Assists',
            color_continuous_scale='Teal',
            text='Assists'
        )

        fig.update_layout(
            plot_bgcolor='rgba(0,0,0,0)',
            paper_bgcolor='rgba(0,0,0,0)',
            font=dict(color='white'),
            showlegend=False,
            height=400,
            margin=dict(l=0, r=0, t=30, b=0)
        )

        fig.update_traces(textposition='outside')
        fig.update_yaxes(categoryorder='total ascending')

        st.plotly_chart(fig, use_container_width=True)

    st.markdown("---")

    # Team Performance Section
    st.markdown("### 🏆 Team Performance Highlights")

    team_perf = loader.get_team_performance()

    if not team_perf.empty:
        col1, col2 = st.columns(2)

        with col1:
            st.markdown("#### Top 10 Teams by Goals Per Match")

            top_teams_goals = team_perf.nlargest(10, 'goals_per_match')[['name', 'goals_per_match', 'total_goals_scored']].copy()

            fig = px.bar(
                top_teams_goals,
                x='name',
                y='goals_per_match',
                color='goals_per_match',
                color_continuous_scale='Viridis',
                text='goals_per_match',
                labels={'goals_per_match': 'Goals per Match', 'name': 'Team'}
            )

            fig.update_layout(
                plot_bgcolor='rgba(0,0,0,0)',
                paper_bgcolor='rgba(0,0,0,0)',
                font=dict(color='white'),
                showlegend=False,
                height=400,
                xaxis_tickangle=-45,
                margin=dict(l=0, r=0, t=30, b=0)
            )

            fig.update_traces(texttemplate='%{text:.2f}', textposition='outside')

            st.plotly_chart(fig, use_container_width=True)

        with col2:
            st.markdown("#### Top 10 Teams by Total Goals")

            top_teams_total = team_perf.nlargest(10, 'total_goals_scored')[['name', 'total_goals_scored']].copy()

            fig = px.bar(
                top_teams_total,
                x='name',
                y='total_goals_scored',
                color='total_goals_scored',
                color_continuous_scale='Reds',
                text='total_goals_scored',
                labels={'total_goals_scored': 'Total Goals', 'name': 'Team'}
            )

            fig.update_layout(
                plot_bgcolor='rgba(0,0,0,0)',
                paper_bgcolor='rgba(0,0,0,0)',
                font=dict(color='white'),
                showlegend=False,
                height=400,
                xaxis_tickangle=-45,
                margin=dict(l=0, r=0, t=30, b=0)
            )

            fig.update_traces(textposition='outside')

            st.plotly_chart(fig, use_container_width=True)

    st.markdown("---")

    # Summary Statistics Table
    st.markdown("### 📋 Quick Statistics Summary")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.markdown("**⚽ Attacking Stats**")
        st.dataframe({
            'Metric': ['Total Goals', 'Total Assists', 'Total Shots', 'Shots on Target'],
            'Value': [
                df['totalGoals_value'].sum(),
                df['goalAssists_value'].sum(),
                df['totalShots_value'].sum(),
                df['shotsOnTarget_value'].sum()
            ]
        }, hide_index=True, use_container_width=True)

    with col2:
        st.markdown("**🧤 Defensive Stats**")
        st.dataframe({
            'Metric': ['Goals Conceded', 'Total Saves', 'Yellow Cards', 'Red Cards'],
            'Value': [
                df['goalsConceded_value'].sum(),
                df['saves_value'].sum(),
                df['yellowCards_value'].sum(),
                df['redCards_value'].sum()
            ]
        }, hide_index=True, use_container_width=True)

    with col3:
        st.markdown("**📊 Average Stats**")
        avg_goals = df['totalGoals_value'].mean()
        avg_assists = df['goalAssists_value'].mean()
        avg_shots = df['totalShots_value'].mean()
        avg_appearances = df['appearances_value'].mean()

        st.dataframe({
            'Metric': ['Avg Goals', 'Avg Assists', 'Avg Shots', 'Avg Appearances'],
            'Value': [
                f"{avg_goals:.2f}",
                f"{avg_assists:.2f}",
                f"{avg_shots:.2f}",
                f"{avg_appearances:.2f}"
            ]
        }, hide_index=True, use_container_width=True)
