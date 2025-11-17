"""
Player Statistics Page - Detailed player performance analysis
"""

import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots


def render(data, loader, selected_season):
    """
    Render the player statistics page

    Args:
        data: Dictionary containing all dataframes
        loader: UEFADataLoader instance
        selected_season: Selected season (2024, 2025, or None for all)
    """

    st.markdown("## 👤 Player Statistics")

    if data['final'].empty:
        st.warning("No data available for the selected season.")
        return

    df = data['final']

    # Season info
    season_text = f"Season {selected_season}" if selected_season else "All Seasons"
    st.markdown(f"<div class='info-box'><p><strong>Viewing:</strong> {season_text} | <strong>Total Players:</strong> {df['athleteId'].nunique():,}</p></div>",
                unsafe_allow_html=True)

    # Tabs for different views
    tab1, tab2, tab3, tab4 = st.tabs(["🏅 Top Performers", "📊 Player Comparison", "🔍 Player Search", "📈 Statistics Distribution"])

    # TAB 1: Top Performers
    with tab1:
        st.markdown("### 🏆 Top Performing Players")

        col1, col2 = st.columns(2)

        with col1:
            metric_choice = st.selectbox(
                "Select Metric:",
                ["Goals", "Assists", "Shots on Target", "Total Shots", "Appearances", "Shot Accuracy"],
                key="metric_top_players"
            )

        with col2:
            top_n = st.slider("Number of players to show:", 5, 20, 10, key="top_n_players")

        # Map metric to column name
        metric_map = {
            "Goals": "totalGoals_value",
            "Assists": "goalAssists_value",
            "Shots on Target": "shotsOnTarget_value",
            "Total Shots": "totalShots_value",
            "Appearances": "appearances_value",
            "Shot Accuracy": "shot_accuracy"
        }

        selected_metric = metric_map[metric_choice]

        # Get top players
        top_players = df.nlargest(top_n, selected_metric)[
            ['fullName', 'name', selected_metric, 'appearances_value']
        ].copy()

        # Create visualization
        col1, col2 = st.columns([2, 1])

        with col1:
            fig = px.bar(
                top_players,
                y='fullName',
                x=selected_metric,
                orientation='h',
                color=selected_metric,
                color_continuous_scale='Blues',
                text=selected_metric,
                labels={selected_metric: metric_choice, 'fullName': 'Player'},
                title=f'Top {top_n} Players by {metric_choice}'
            )

            fig.update_layout(
                plot_bgcolor='rgba(0,0,0,0)',
                paper_bgcolor='rgba(0,0,0,0)',
                font=dict(color='white'),
                showlegend=False,
                height=500,
                yaxis={'categoryorder': 'total ascending'}
            )

            fig.update_traces(texttemplate='%{text}', textposition='outside')

            st.plotly_chart(fig, use_container_width=True)

        with col2:
            st.markdown(f"#### Top {min(5, top_n)} Leaders")
            top_5 = top_players.head(5)
            for idx, row in top_5.iterrows():
                st.markdown(f"""
                    <div style='background: #1E2130; padding: 0.75rem; border-radius: 8px; margin-bottom: 0.5rem; border-left: 3px solid #00B2A9;'>
                        <strong style='color: #00B2A9;'>{row['fullName']}</strong><br>
                        <span style='color: #888; font-size: 0.85rem;'>{row['name']}</span><br>
                        <span style='color: white; font-size: 1.2rem; font-weight: 700;'>{row[selected_metric]}</span> {metric_choice}
                    </div>
                """, unsafe_allow_html=True)

        # Multiple metrics comparison
        st.markdown("---")
        st.markdown("### 📊 Multi-Metric Analysis")

        col1, col2 = st.columns(2)

        with col1:
            # Goals vs Assists scatter
            df_attacking = df[df['appearances_value'] >= 3].copy()  # Filter for players with 3+ appearances

            fig = px.scatter(
                df_attacking,
                x='totalGoals_value',
                y='goalAssists_value',
                size='appearances_value',
                color='totalShots_value',
                hover_data=['fullName', 'name'],
                labels={
                    'totalGoals_value': 'Goals',
                    'goalAssists_value': 'Assists',
                    'appearances_value': 'Appearances',
                    'totalShots_value': 'Total Shots'
                },
                title='Goals vs Assists (Players with 3+ Appearances)',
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
            # Shot accuracy analysis
            df_shooters = df[(df['totalShots_value'] > 0) & (df['appearances_value'] >= 3)].copy()

            fig = px.scatter(
                df_shooters,
                x='totalShots_value',
                y='shot_accuracy',
                size='totalGoals_value',
                color='name',
                hover_data=['fullName'],
                labels={
                    'totalShots_value': 'Total Shots',
                    'shot_accuracy': 'Shot Accuracy (%)',
                    'totalGoals_value': 'Goals'
                },
                title='Shot Volume vs Accuracy'
            )

            fig.update_layout(
                plot_bgcolor='rgba(0,0,0,0)',
                paper_bgcolor='rgba(0,0,0,0)',
                font=dict(color='white'),
                height=400,
                showlegend=False
            )

            st.plotly_chart(fig, use_container_width=True)

    # TAB 2: Player Comparison
    with tab2:
        st.markdown("### ⚖️ Compare Players")

        # Get list of players with at least 1 appearance
        active_players = df[df['appearances_value'] > 0].sort_values('fullName')['fullName'].unique()

        col1, col2 = st.columns(2)

        with col1:
            player1 = st.selectbox("Select Player 1:", active_players, key="player1")

        with col2:
            player2 = st.selectbox("Select Player 2:", active_players, key="player2")

        if player1 and player2:
            # Get player data
            p1_data = df[df['fullName'] == player1].iloc[0]
            p2_data = df[df['fullName'] == player2].iloc[0]

            # Display player info
            col1, col2 = st.columns(2)

            with col1:
                st.markdown(f"""
                    <div style='background: linear-gradient(135deg, #034694 0%, #00B2A9 100%); padding: 1.5rem; border-radius: 10px; text-align: center;'>
                        <h3 style='color: white; margin: 0;'>{p1_data['fullName']}</h3>
                        <p style='color: rgba(255,255,255,0.8); margin: 0.5rem 0;'>{p1_data['name']}</p>
                    </div>
                """, unsafe_allow_html=True)

            with col2:
                st.markdown(f"""
                    <div style='background: linear-gradient(135deg, #00B2A9 0%, #034694 100%); padding: 1.5rem; border-radius: 10px; text-align: center;'>
                        <h3 style='color: white; margin: 0;'>{p2_data['fullName']}</h3>
                        <p style='color: rgba(255,255,255,0.8); margin: 0.5rem 0;'>{p2_data['name']}</p>
                    </div>
                """, unsafe_allow_html=True)

            # Comparison metrics
            comparison_metrics = {
                'Appearances': 'appearances_value',
                'Goals': 'totalGoals_value',
                'Assists': 'goalAssists_value',
                'Total Shots': 'totalShots_value',
                'Shots on Target': 'shotsOnTarget_value',
                'Shot Accuracy %': 'shot_accuracy',
                'Yellow Cards': 'yellowCards_value',
                'Red Cards': 'redCards_value'
            }

            # Create comparison chart
            metrics = list(comparison_metrics.keys())
            p1_values = [p1_data[comparison_metrics[m]] for m in metrics]
            p2_values = [p2_data[comparison_metrics[m]] for m in metrics]

            fig = go.Figure()

            fig.add_trace(go.Bar(
                name=player1,
                y=metrics,
                x=p1_values,
                orientation='h',
                marker=dict(color='#034694')
            ))

            fig.add_trace(go.Bar(
                name=player2,
                y=metrics,
                x=p2_values,
                orientation='h',
                marker=dict(color='#00B2A9')
            ))

            fig.update_layout(
                barmode='group',
                plot_bgcolor='rgba(0,0,0,0)',
                paper_bgcolor='rgba(0,0,0,0)',
                font=dict(color='white'),
                height=400,
                title='Head-to-Head Comparison',
                xaxis_title='Value',
                yaxis_title='Metric'
            )

            st.plotly_chart(fig, use_container_width=True)

            # Comparison table
            st.markdown("#### Detailed Comparison")
            comparison_df = pd.DataFrame({
                'Metric': metrics,
                player1: p1_values,
                player2: p2_values
            })

            # Add difference column
            comparison_df['Difference'] = comparison_df.apply(
                lambda row: f"{row[player1] - row[player2]:+.2f}",
                axis=1
            )

            st.dataframe(comparison_df, use_container_width=True, hide_index=True)

    # TAB 3: Player Search
    with tab3:
        st.markdown("### 🔍 Search and Filter Players")

        # Filters
        col1, col2, col3 = st.columns(3)

        with col1:
            team_filter = st.multiselect(
                "Filter by Team:",
                options=sorted(df['name'].unique()),
                key="team_filter"
            )

        with col2:
            min_goals = st.number_input("Min Goals:", min_value=0, value=0, key="min_goals")

        with col3:
            min_appearances = st.number_input("Min Appearances:", min_value=0, value=0, key="min_apps")

        # Apply filters
        filtered_df = df.copy()

        if team_filter:
            filtered_df = filtered_df[filtered_df['name'].isin(team_filter)]

        filtered_df = filtered_df[
            (filtered_df['totalGoals_value'] >= min_goals) &
            (filtered_df['appearances_value'] >= min_appearances)
        ]

        # Search box
        search_term = st.text_input("🔎 Search player by name:", key="player_search")

        if search_term:
            filtered_df = filtered_df[
                filtered_df['fullName'].str.contains(search_term, case=False, na=False)
            ]

        # Display results
        st.markdown(f"**Found {len(filtered_df)} player(s)**")

        # Select columns to display
        display_cols = [
            'fullName', 'name', 'appearances_value', 'totalGoals_value',
            'goalAssists_value', 'totalShots_value', 'shotsOnTarget_value',
            'shot_accuracy', 'yellowCards_value', 'redCards_value'
        ]

        display_df = filtered_df[display_cols].copy()
        display_df.columns = [
            'Player', 'Team', 'Apps', 'Goals', 'Assists',
            'Shots', 'On Target', 'Shot Acc %', 'Yellow', 'Red'
        ]

        # Sort options
        sort_by = st.selectbox(
            "Sort by:",
            ['Goals', 'Assists', 'Apps', 'Shots', 'Shot Acc %'],
            key="sort_by_player"
        )

        display_df = display_df.sort_values(sort_by, ascending=False)

        st.dataframe(
            display_df,
            use_container_width=True,
            hide_index=True,
            height=400
        )

    # TAB 4: Statistics Distribution
    with tab4:
        st.markdown("### 📈 Statistical Distributions")

        col1, col2 = st.columns(2)

        with col1:
            # Goals distribution
            fig = px.histogram(
                df[df['totalGoals_value'] > 0],
                x='totalGoals_value',
                nbins=20,
                title='Distribution of Goals Scored',
                labels={'totalGoals_value': 'Goals'},
                color_discrete_sequence=['#034694']
            )

            fig.update_layout(
                plot_bgcolor='rgba(0,0,0,0)',
                paper_bgcolor='rgba(0,0,0,0)',
                font=dict(color='white'),
                height=350
            )

            st.plotly_chart(fig, use_container_width=True)

        with col2:
            # Assists distribution
            fig = px.histogram(
                df[df['goalAssists_value'] > 0],
                x='goalAssists_value',
                nbins=15,
                title='Distribution of Assists',
                labels={'goalAssists_value': 'Assists'},
                color_discrete_sequence=['#00B2A9']
            )

            fig.update_layout(
                plot_bgcolor='rgba(0,0,0,0)',
                paper_bgcolor='rgba(0,0,0,0)',
                font=dict(color='white'),
                height=350
            )

            st.plotly_chart(fig, use_container_width=True)

        # Box plots
        col1, col2 = st.columns(2)

        with col1:
            # Goals per appearance by team
            df_active = df[df['appearances_value'] >= 3].copy()

            fig = px.box(
                df_active,
                y='goals_per_appearance',
                x='name',
                title='Goals per Appearance by Team (Players with 3+ Apps)',
                labels={'goals_per_appearance': 'Goals/Appearance', 'name': 'Team'},
                color_discrete_sequence=['#034694']
            )

            fig.update_layout(
                plot_bgcolor='rgba(0,0,0,0)',
                paper_bgcolor='rgba(0,0,0,0)',
                font=dict(color='white'),
                height=400,
                xaxis_tickangle=-45,
                showlegend=False
            )

            st.plotly_chart(fig, use_container_width=True)

        with col2:
            # Shot accuracy by team
            df_shooters = df[(df['totalShots_value'] > 0) & (df['appearances_value'] >= 3)].copy()

            fig = px.box(
                df_shooters,
                y='shot_accuracy',
                x='name',
                title='Shot Accuracy by Team (Players with 3+ Apps)',
                labels={'shot_accuracy': 'Shot Accuracy (%)', 'name': 'Team'},
                color_discrete_sequence=['#00B2A9']
            )

            fig.update_layout(
                plot_bgcolor='rgba(0,0,0,0)',
                paper_bgcolor='rgba(0,0,0,0)',
                font=dict(color='white'),
                height=400,
                xaxis_tickangle=-45,
                showlegend=False
            )

            st.plotly_chart(fig, use_container_width=True)
