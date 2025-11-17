"""
Team Analysis Page - Comprehensive team performance analysis
"""

import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots


def render(data, loader, selected_season):
    """
    Render the team analysis page

    Args:
        data: Dictionary containing all dataframes
        loader: UEFADataLoader instance
        selected_season: Selected season (2024, 2025, or None for all)
    """

    st.markdown("## 🏆 Team Analysis")

    if data['final'].empty:
        st.warning("No data available for the selected season.")
        return

    df = data['final']
    team_perf = loader.get_team_performance()

    # Season info
    season_text = f"Season {selected_season}" if selected_season else "All Seasons"
    st.markdown(f"<div class='info-box'><p><strong>Viewing:</strong> {season_text} | <strong>Total Teams:</strong> {df['name'].nunique()}</p></div>",
                unsafe_allow_html=True)

    # Tabs for different views
    tab1, tab2, tab3, tab4 = st.tabs(["📊 Team Performance", "⚔️ Team Comparison", "🎯 Attacking Stats", "🛡️ Defensive Stats"])

    # TAB 1: Team Performance Overview
    with tab1:
        st.markdown("### 🏅 Team Performance Overview")

        if team_perf.empty:
            st.warning("No team performance data available.")
            return

        # Key metrics
        col1, col2, col3, col4 = st.columns(4)

        with col1:
            top_scorer_team = team_perf.nlargest(1, 'total_goals_scored').iloc[0]
            st.metric(
                label="🥇 Top Scoring Team",
                value=top_scorer_team['name'],
                delta=f"{top_scorer_team['total_goals_scored']} goals"
            )

        with col2:
            best_gpm = team_perf.nlargest(1, 'goals_per_match').iloc[0]
            st.metric(
                label="⚽ Best Goals/Match",
                value=best_gpm['name'],
                delta=f"{best_gpm['goals_per_match']:.2f} GPM"
            )

        with col3:
            top_assists_team = team_perf.nlargest(1, 'total_assists').iloc[0]
            st.metric(
                label="🎯 Most Assists",
                value=top_assists_team['name'],
                delta=f"{top_assists_team['total_assists']} assists"
            )

        with col4:
            best_accuracy = team_perf.nlargest(1, 'shot_accuracy').iloc[0]
            st.metric(
                label="🎯 Best Shot Accuracy",
                value=best_accuracy['name'],
                delta=f"{best_accuracy['shot_accuracy']:.1f}%"
            )

        st.markdown("---")

        # Performance visualizations
        col1, col2 = st.columns(2)

        with col1:
            # Top 10 teams by goals per match
            top_gpm = team_perf.nlargest(10, 'goals_per_match')

            fig = px.bar(
                top_gpm,
                x='name',
                y='goals_per_match',
                color='goals_per_match',
                color_continuous_scale='Blues',
                text='goals_per_match',
                title='Top 10 Teams by Goals per Match',
                labels={'goals_per_match': 'Goals/Match', 'name': 'Team'}
            )

            fig.update_layout(
                plot_bgcolor='rgba(0,0,0,0)',
                paper_bgcolor='rgba(0,0,0,0)',
                font=dict(color='white'),
                showlegend=False,
                height=400,
                xaxis_tickangle=-45
            )

            fig.update_traces(texttemplate='%{text:.2f}', textposition='outside')

            st.plotly_chart(fig, use_container_width=True)

        with col2:
            # Top 10 teams by total goals
            top_goals = team_perf.nlargest(10, 'total_goals_scored')

            fig = px.bar(
                top_goals,
                x='name',
                y='total_goals_scored',
                color='total_goals_scored',
                color_continuous_scale='Reds',
                text='total_goals_scored',
                title='Top 10 Teams by Total Goals',
                labels={'total_goals_scored': 'Total Goals', 'name': 'Team'}
            )

            fig.update_layout(
                plot_bgcolor='rgba(0,0,0,0)',
                paper_bgcolor='rgba(0,0,0,0)',
                font=dict(color='white'),
                showlegend=False,
                height=400,
                xaxis_tickangle=-45
            )

            fig.update_traces(textposition='outside')

            st.plotly_chart(fig, use_container_width=True)

        # Comprehensive team table
        st.markdown("### 📋 Team Statistics Table")

        display_team_perf = team_perf[[
            'name', 'total_goals_scored', 'total_assists', 'goals_per_match',
            'total_goals_conceded', 'goals_conceded_per_match', 'shot_accuracy',
            'total_yellow_cards', 'total_red_cards'
        ]].copy()

        display_team_perf.columns = [
            'Team', 'Goals', 'Assists', 'Goals/Match', 'Conceded',
            'Conceded/Match', 'Shot Acc %', 'Yellow', 'Red'
        ]

        # Round numerical columns
        display_team_perf['Goals/Match'] = display_team_perf['Goals/Match'].round(2)
        display_team_perf['Conceded/Match'] = display_team_perf['Conceded/Match'].round(2)
        display_team_perf['Shot Acc %'] = display_team_perf['Shot Acc %'].round(1)

        # Sort by goals
        display_team_perf = display_team_perf.sort_values('Goals', ascending=False)

        st.dataframe(
            display_team_perf,
            use_container_width=True,
            hide_index=True,
            height=400
        )

    # TAB 2: Team Comparison
    with tab2:
        st.markdown("### ⚔️ Compare Two Teams")

        col1, col2 = st.columns(2)

        teams_list = sorted(team_perf['name'].unique())

        with col1:
            team1 = st.selectbox("Select Team 1:", teams_list, key="team1")

        with col2:
            team2 = st.selectbox("Select Team 2:", teams_list, index=1 if len(teams_list) > 1 else 0, key="team2")

        if team1 and team2:
            # Get team data
            t1_data = team_perf[team_perf['name'] == team1].iloc[0]
            t2_data = team_perf[team_perf['name'] == team2].iloc[0]

            # Display team names
            col1, col2 = st.columns(2)

            with col1:
                st.markdown(f"""
                    <div style='background: linear-gradient(135deg, #034694 0%, #00B2A9 100%); padding: 1.5rem; border-radius: 10px; text-align: center;'>
                        <h2 style='color: white; margin: 0;'>{team1}</h2>
                    </div>
                """, unsafe_allow_html=True)

            with col2:
                st.markdown(f"""
                    <div style='background: linear-gradient(135deg, #00B2A9 0%, #034694 100%); padding: 1.5rem; border-radius: 10px; text-align: center;'>
                        <h2 style='color: white; margin: 0;'>{team2}</h2>
                    </div>
                """, unsafe_allow_html=True)

            st.markdown("---")

            # Comparison metrics
            comparison_metrics = {
                'Total Goals': 'total_goals_scored',
                'Total Assists': 'total_assists',
                'Goals/Match': 'goals_per_match',
                'Goals Conceded': 'total_goals_conceded',
                'Conceded/Match': 'goals_conceded_per_match',
                'Total Shots': 'total_shots',
                'Shots on Target': 'total_shots_on_target',
                'Shot Accuracy %': 'shot_accuracy',
                'Yellow Cards': 'total_yellow_cards',
                'Red Cards': 'total_red_cards'
            }

            # Create comparison chart
            metrics = list(comparison_metrics.keys())
            t1_values = [t1_data[comparison_metrics[m]] for m in metrics]
            t2_values = [t2_data[comparison_metrics[m]] for m in metrics]

            fig = go.Figure()

            fig.add_trace(go.Bar(
                name=team1,
                y=metrics,
                x=t1_values,
                orientation='h',
                marker=dict(color='#034694'),
                text=t1_values,
                texttemplate='%{text:.1f}',
                textposition='outside'
            ))

            fig.add_trace(go.Bar(
                name=team2,
                y=metrics,
                x=t2_values,
                orientation='h',
                marker=dict(color='#00B2A9'),
                text=t2_values,
                texttemplate='%{text:.1f}',
                textposition='outside'
            ))

            fig.update_layout(
                barmode='group',
                plot_bgcolor='rgba(0,0,0,0)',
                paper_bgcolor='rgba(0,0,0,0)',
                font=dict(color='white'),
                height=500,
                title='Head-to-Head Comparison',
                xaxis_title='Value',
                yaxis_title='Metric'
            )

            st.plotly_chart(fig, use_container_width=True)

            # Detailed comparison table
            st.markdown("#### Detailed Comparison Table")

            comparison_df = pd.DataFrame({
                'Metric': metrics,
                team1: [f"{v:.2f}" for v in t1_values],
                team2: [f"{v:.2f}" for v in t2_values]
            })

            # Winner column
            comparison_df['Leader'] = comparison_df.apply(
                lambda row: team1 if float(row[team1]) > float(row[team2]) else (team2 if float(row[team1]) < float(row[team2]) else 'Tied'),
                axis=1
            )

            st.dataframe(comparison_df, use_container_width=True, hide_index=True)

    # TAB 3: Attacking Statistics
    with tab3:
        st.markdown("### 🎯 Attacking Performance")

        col1, col2 = st.columns(2)

        with col1:
            # Goals vs Assists scatter
            fig = px.scatter(
                team_perf,
                x='total_goals_scored',
                y='total_assists',
                size='total_shots',
                color='shot_accuracy',
                hover_data=['name'],
                labels={
                    'total_goals_scored': 'Total Goals',
                    'total_assists': 'Total Assists',
                    'total_shots': 'Total Shots',
                    'shot_accuracy': 'Shot Accuracy %'
                },
                title='Goals vs Assists (Size = Shots)',
                color_continuous_scale='Viridis'
            )

            fig.update_layout(
                plot_bgcolor='rgba(0,0,0,0)',
                paper_bgcolor='rgba(0,0,0,0)',
                font=dict(color='white'),
                height=400
            )

            st.plotly_chart(fig, use_container_width=True)

        with col2:
            # Top teams by shot accuracy
            top_accuracy = team_perf.nlargest(10, 'shot_accuracy')

            fig = px.bar(
                top_accuracy,
                x='name',
                y='shot_accuracy',
                color='shot_accuracy',
                color_continuous_scale='Greens',
                text='shot_accuracy',
                title='Top 10 Teams by Shot Accuracy',
                labels={'shot_accuracy': 'Accuracy %', 'name': 'Team'}
            )

            fig.update_layout(
                plot_bgcolor='rgba(0,0,0,0)',
                paper_bgcolor='rgba(0,0,0,0)',
                font=dict(color='white'),
                showlegend=False,
                height=400,
                xaxis_tickangle=-45
            )

            fig.update_traces(texttemplate='%{text:.1f}%', textposition='outside')

            st.plotly_chart(fig, use_container_width=True)

        # Attacking efficiency analysis
        st.markdown("---")
        st.markdown("### 📈 Attacking Efficiency Analysis")

        col1, col2 = st.columns(2)

        with col1:
            # Goals per shot
            team_perf['goals_per_shot'] = team_perf.apply(
                lambda row: (row['total_goals_scored'] / row['total_shots'] * 100) if row['total_shots'] > 0 else 0,
                axis=1
            )

            top_efficiency = team_perf.nlargest(10, 'goals_per_shot')

            fig = px.bar(
                top_efficiency,
                x='name',
                y='goals_per_shot',
                color='goals_per_shot',
                color_continuous_scale='Oranges',
                text='goals_per_shot',
                title='Top 10 Teams by Goals per Shot (%)',
                labels={'goals_per_shot': 'Goals/Shot %', 'name': 'Team'}
            )

            fig.update_layout(
                plot_bgcolor='rgba(0,0,0,0)',
                paper_bgcolor='rgba(0,0,0,0)',
                font=dict(color='white'),
                showlegend=False,
                height=400,
                xaxis_tickangle=-45
            )

            fig.update_traces(texttemplate='%{text:.1f}%', textposition='outside')

            st.plotly_chart(fig, use_container_width=True)

        with col2:
            # Assists vs Goals ratio
            team_perf['assists_per_goal'] = team_perf.apply(
                lambda row: (row['total_assists'] / row['total_goals_scored']) if row['total_goals_scored'] > 0 else 0,
                axis=1
            )

            top_playmakers = team_perf.nlargest(10, 'total_assists')

            fig = px.bar(
                top_playmakers,
                x='name',
                y='total_assists',
                color='assists_per_goal',
                color_continuous_scale='Purples',
                text='total_assists',
                title='Top 10 Teams by Total Assists',
                labels={'total_assists': 'Assists', 'name': 'Team', 'assists_per_goal': 'Assists/Goal'}
            )

            fig.update_layout(
                plot_bgcolor='rgba(0,0,0,0)',
                paper_bgcolor='rgba(0,0,0,0)',
                font=dict(color='white'),
                height=400,
                xaxis_tickangle=-45
            )

            fig.update_traces(textposition='outside')

            st.plotly_chart(fig, use_container_width=True)

    # TAB 4: Defensive Statistics
    with tab4:
        st.markdown("### 🛡️ Defensive Performance")

        col1, col2 = st.columns(2)

        with col1:
            # Best defensive teams (lowest conceded per match)
            best_defense = team_perf.nsmallest(10, 'goals_conceded_per_match')

            fig = px.bar(
                best_defense,
                x='name',
                y='goals_conceded_per_match',
                color='goals_conceded_per_match',
                color_continuous_scale='Blues_r',
                text='goals_conceded_per_match',
                title='Top 10 Teams by Lowest Goals Conceded/Match',
                labels={'goals_conceded_per_match': 'Conceded/Match', 'name': 'Team'}
            )

            fig.update_layout(
                plot_bgcolor='rgba(0,0,0,0)',
                paper_bgcolor='rgba(0,0,0,0)',
                font=dict(color='white'),
                showlegend=False,
                height=400,
                xaxis_tickangle=-45
            )

            fig.update_traces(texttemplate='%{text:.2f}', textposition='outside')

            st.plotly_chart(fig, use_container_width=True)

        with col2:
            # Most saves
            top_saves = team_perf.nlargest(10, 'total_saves')

            fig = px.bar(
                top_saves,
                x='name',
                y='total_saves',
                color='total_saves',
                color_continuous_scale='Teal',
                text='total_saves',
                title='Top 10 Teams by Total Saves',
                labels={'total_saves': 'Saves', 'name': 'Team'}
            )

            fig.update_layout(
                plot_bgcolor='rgba(0,0,0,0)',
                paper_bgcolor='rgba(0,0,0,0)',
                font=dict(color='white'),
                showlegend=False,
                height=400,
                xaxis_tickangle=-45
            )

            fig.update_traces(textposition='outside')

            st.plotly_chart(fig, use_container_width=True)

        # Discipline analysis
        st.markdown("---")
        st.markdown("### ⚠️ Disciplinary Records")

        col1, col2 = st.columns(2)

        with col1:
            # Most yellow cards
            top_yellows = team_perf.nlargest(10, 'total_yellow_cards')

            fig = px.bar(
                top_yellows,
                x='name',
                y='total_yellow_cards',
                color='total_yellow_cards',
                color_continuous_scale='YlOrRd',
                text='total_yellow_cards',
                title='Top 10 Teams by Yellow Cards',
                labels={'total_yellow_cards': 'Yellow Cards', 'name': 'Team'}
            )

            fig.update_layout(
                plot_bgcolor='rgba(0,0,0,0)',
                paper_bgcolor='rgba(0,0,0,0)',
                font=dict(color='white'),
                showlegend=False,
                height=400,
                xaxis_tickangle=-45
            )

            fig.update_traces(textposition='outside')

            st.plotly_chart(fig, use_container_width=True)

        with col2:
            # Cards distribution scatter
            fig = px.scatter(
                team_perf,
                x='total_yellow_cards',
                y='total_red_cards',
                size='total_goals_conceded',
                color='name',
                hover_data=['name'],
                labels={
                    'total_yellow_cards': 'Yellow Cards',
                    'total_red_cards': 'Red Cards',
                    'total_goals_conceded': 'Goals Conceded'
                },
                title='Disciplinary Record (Size = Goals Conceded)'
            )

            fig.update_layout(
                plot_bgcolor='rgba(0,0,0,0)',
                paper_bgcolor='rgba(0,0,0,0)',
                font=dict(color='white'),
                showlegend=False,
                height=400
            )

            st.plotly_chart(fig, use_container_width=True)
