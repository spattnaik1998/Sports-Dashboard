"""
Goalkeeper Analysis Page - Specialized metrics for goalkeepers
"""

import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go


def render(data, loader, selected_season):
    """
    Render the goalkeeper analysis page

    Args:
        data: Dictionary containing all dataframes
        loader: UEFADataLoader instance
        selected_season: Selected season (2024, 2025, or None for all)
    """

    st.markdown("## 🧤 Goalkeeper Analysis")

    if data['final'].empty:
        st.warning("No data available for the selected season.")
        return

    df = data['final']

    # Filter for goalkeepers (players who have faced shots and made saves)
    df_gk = df[(df['shotsFaced_value'] > 0) | (df['saves_value'] > 0)].copy()

    if df_gk.empty:
        st.warning("No goalkeeper data available for the selected season.")
        return

    # Season info
    season_text = f"Season {selected_season}" if selected_season else "All Seasons"
    st.markdown(f"<div class='info-box'><p><strong>Viewing:</strong> {season_text} | <strong>Total Goalkeepers:</strong> {len(df_gk)}</p></div>",
                unsafe_allow_html=True)

    # Tabs for different views
    tab1, tab2, tab3 = st.tabs(["🏅 Top Goalkeepers", "📊 Performance Metrics", "📈 Statistical Analysis"])

    # TAB 1: Top Goalkeepers
    with tab1:
        st.markdown("### 🏆 Top Performing Goalkeepers")

        # Key metrics
        col1, col2, col3, col4 = st.columns(4)

        with col1:
            top_saver = df_gk.nlargest(1, 'saves_value').iloc[0]
            st.metric(
                label="🥇 Most Saves",
                value=top_saver['fullName'],
                delta=f"{int(top_saver['saves_value'])} saves"
            )

        with col2:
            # Best save percentage (min 10 shots faced)
            df_gk_active = df_gk[df_gk['shotsFaced_value'] >= 10].copy()
            if not df_gk_active.empty:
                best_pct = df_gk_active.nlargest(1, 'save_percentage').iloc[0]
                st.metric(
                    label="📊 Best Save %",
                    value=best_pct['fullName'],
                    delta=f"{best_pct['save_percentage']:.1f}%"
                )

        with col3:
            most_shots_faced = df_gk.nlargest(1, 'shotsFaced_value').iloc[0]
            st.metric(
                label="🎯 Most Shots Faced",
                value=most_shots_faced['fullName'],
                delta=f"{int(most_shots_faced['shotsFaced_value'])} shots"
            )

        with col4:
            # Fewest goals conceded per appearance (min 3 apps)
            df_gk_min_apps = df_gk[df_gk['appearances_value'] >= 3].copy()
            if not df_gk_min_apps.empty:
                best_def = df_gk_min_apps.nsmallest(1, 'goals_conceded_per_appearance').iloc[0]
                st.metric(
                    label="🛡️ Best Def. Record",
                    value=best_def['fullName'],
                    delta=f"{best_def['goals_conceded_per_appearance']:.2f} conceded/app"
                )

        st.markdown("---")

        # Top goalkeepers visualizations
        col1, col2 = st.columns(2)

        with col1:
            # Top 10 by saves
            top_saves = df_gk.nlargest(10, 'saves_value')

            fig = px.bar(
                top_saves,
                y='fullName',
                x='saves_value',
                orientation='h',
                color='save_percentage',
                color_continuous_scale='Blues',
                text='saves_value',
                labels={'saves_value': 'Total Saves', 'fullName': 'Goalkeeper', 'save_percentage': 'Save %'},
                title='Top 10 Goalkeepers by Total Saves'
            )

            fig.update_layout(
                plot_bgcolor='rgba(0,0,0,0)',
                paper_bgcolor='rgba(0,0,0,0)',
                font=dict(color='white'),
                height=450,
                yaxis={'categoryorder': 'total ascending'}
            )

            fig.update_traces(textposition='outside')

            st.plotly_chart(fig, use_container_width=True)

        with col2:
            # Top 10 by save percentage (min 10 shots faced)
            df_gk_qualified = df_gk[df_gk['shotsFaced_value'] >= 10].copy()
            top_save_pct = df_gk_qualified.nlargest(10, 'save_percentage')

            fig = px.bar(
                top_save_pct,
                y='fullName',
                x='save_percentage',
                orientation='h',
                color='saves_value',
                color_continuous_scale='Greens',
                text='save_percentage',
                labels={'save_percentage': 'Save %', 'fullName': 'Goalkeeper', 'saves_value': 'Total Saves'},
                title='Top 10 Goalkeepers by Save % (10+ Shots Faced)'
            )

            fig.update_layout(
                plot_bgcolor='rgba(0,0,0,0)',
                paper_bgcolor='rgba(0,0,0,0)',
                font=dict(color='white'),
                height=450,
                yaxis={'categoryorder': 'total ascending'}
            )

            fig.update_traces(texttemplate='%{text:.1f}%', textposition='outside')

            st.plotly_chart(fig, use_container_width=True)

        # Workload vs Performance
        st.markdown("---")
        st.markdown("### 📊 Workload vs Performance Analysis")

        col1, col2 = st.columns(2)

        with col1:
            # Shots faced vs saves scatter
            fig = px.scatter(
                df_gk[df_gk['shotsFaced_value'] > 0],
                x='shotsFaced_value',
                y='saves_value',
                size='appearances_value',
                color='save_percentage',
                hover_data=['fullName', 'name'],
                labels={
                    'shotsFaced_value': 'Shots Faced',
                    'saves_value': 'Saves Made',
                    'appearances_value': 'Appearances',
                    'save_percentage': 'Save %'
                },
                title='Shots Faced vs Saves Made',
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
            # Goals conceded vs appearances
            df_gk_apps = df_gk[df_gk['appearances_value'] > 0].copy()

            fig = px.scatter(
                df_gk_apps,
                x='appearances_value',
                y='goalsConceded_value',
                size='saves_value',
                color='goals_conceded_per_appearance',
                hover_data=['fullName', 'name'],
                labels={
                    'appearances_value': 'Appearances',
                    'goalsConceded_value': 'Goals Conceded',
                    'saves_value': 'Saves',
                    'goals_conceded_per_appearance': 'Conceded/App'
                },
                title='Appearances vs Goals Conceded',
                color_continuous_scale='Reds'
            )

            fig.update_layout(
                plot_bgcolor='rgba(0,0,0,0)',
                paper_bgcolor='rgba(0,0,0,0)',
                font=dict(color='white'),
                height=400
            )

            st.plotly_chart(fig, use_container_width=True)

    # TAB 2: Performance Metrics
    with tab2:
        st.markdown("### 📊 Goalkeeper Performance Metrics")

        # Filters
        col1, col2, col3 = st.columns(3)

        with col1:
            min_appearances = st.number_input("Min Appearances:", min_value=0, value=3, key="gk_min_apps")

        with col2:
            min_shots = st.number_input("Min Shots Faced:", min_value=0, value=5, key="gk_min_shots")

        with col3:
            team_filter_gk = st.multiselect(
                "Filter by Team:",
                options=sorted(df_gk['name'].unique()),
                key="gk_team_filter"
            )

        # Apply filters
        filtered_gk = df_gk[
            (df_gk['appearances_value'] >= min_appearances) &
            (df_gk['shotsFaced_value'] >= min_shots)
        ].copy()

        if team_filter_gk:
            filtered_gk = filtered_gk[filtered_gk['name'].isin(team_filter_gk)]

        st.markdown(f"**Found {len(filtered_gk)} goalkeeper(s)**")

        if not filtered_gk.empty:
            # Performance table
            display_cols = [
                'fullName', 'name', 'appearances_value', 'shotsFaced_value',
                'saves_value', 'save_percentage', 'goalsConceded_value',
                'goals_conceded_per_appearance'
            ]

            display_gk = filtered_gk[display_cols].copy()
            display_gk.columns = [
                'Goalkeeper', 'Team', 'Apps', 'Shots Faced',
                'Saves', 'Save %', 'Conceded', 'Conceded/App'
            ]

            # Round numerical columns
            display_gk['Save %'] = display_gk['Save %'].round(1)
            display_gk['Conceded/App'] = display_gk['Conceded/App'].round(2)

            # Sort by save percentage
            display_gk = display_gk.sort_values('Save %', ascending=False)

            st.dataframe(
                display_gk,
                use_container_width=True,
                hide_index=True,
                height=400
            )

            # Performance distribution
            st.markdown("---")
            st.markdown("### 📈 Performance Distribution")

            col1, col2 = st.columns(2)

            with col1:
                # Save percentage distribution
                fig = px.histogram(
                    filtered_gk,
                    x='save_percentage',
                    nbins=20,
                    title='Distribution of Save Percentage',
                    labels={'save_percentage': 'Save %'},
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
                # Goals conceded per appearance distribution
                fig = px.histogram(
                    filtered_gk,
                    x='goals_conceded_per_appearance',
                    nbins=20,
                    title='Distribution of Goals Conceded per Appearance',
                    labels={'goals_conceded_per_appearance': 'Conceded/App'},
                    color_discrete_sequence=['#00B2A9']
                )

                fig.update_layout(
                    plot_bgcolor='rgba(0,0,0,0)',
                    paper_bgcolor='rgba(0,0,0,0)',
                    font=dict(color='white'),
                    height=350
                )

                st.plotly_chart(fig, use_container_width=True)

    # TAB 3: Statistical Analysis
    with tab3:
        st.markdown("### 📊 Advanced Goalkeeper Statistics")

        # Team-level goalkeeper analysis
        st.markdown("#### Team Goalkeeper Performance")

        team_gk_stats = df_gk.groupby('name').agg(
            total_saves=('saves_value', 'sum'),
            total_shots_faced=('shotsFaced_value', 'sum'),
            total_conceded=('goalsConceded_value', 'sum'),
            avg_save_pct=('save_percentage', 'mean'),
            num_goalkeepers=('athleteId', 'nunique')
        ).reset_index()

        team_gk_stats['team_save_pct'] = team_gk_stats.apply(
            lambda row: (row['total_saves'] / row['total_shots_faced'] * 100) if row['total_shots_faced'] > 0 else 0,
            axis=1
        )

        col1, col2 = st.columns(2)

        with col1:
            # Best team save percentages
            top_team_saves = team_gk_stats.nlargest(10, 'team_save_pct')

            fig = px.bar(
                top_team_saves,
                x='name',
                y='team_save_pct',
                color='team_save_pct',
                color_continuous_scale='Blues',
                text='team_save_pct',
                title='Top 10 Teams by Goalkeeper Save %',
                labels={'team_save_pct': 'Team Save %', 'name': 'Team'}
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
            # Team saves vs shots faced
            fig = px.scatter(
                team_gk_stats,
                x='total_shots_faced',
                y='total_saves',
                size='total_conceded',
                color='team_save_pct',
                hover_data=['name'],
                labels={
                    'total_shots_faced': 'Total Shots Faced',
                    'total_saves': 'Total Saves',
                    'total_conceded': 'Total Conceded',
                    'team_save_pct': 'Save %'
                },
                title='Team Shots Faced vs Saves (Size = Goals Conceded)',
                color_continuous_scale='Viridis'
            )

            fig.update_layout(
                plot_bgcolor='rgba(0,0,0,0)',
                paper_bgcolor='rgba(0,0,0,0)',
                font=dict(color='white'),
                height=400
            )

            st.plotly_chart(fig, use_container_width=True)

        # Individual goalkeeper rankings
        st.markdown("---")
        st.markdown("#### Overall Goalkeeper Rankings")

        # Calculate composite score (min 5 shots faced, 2 apps)
        df_gk_ranked = df_gk[
            (df_gk['shotsFaced_value'] >= 5) &
            (df_gk['appearances_value'] >= 2)
        ].copy()

        if not df_gk_ranked.empty:
            # Normalize metrics for ranking (0-100 scale)
            df_gk_ranked['save_pct_score'] = (df_gk_ranked['save_percentage'] / df_gk_ranked['save_percentage'].max() * 100)

            # Inverse for goals conceded (lower is better)
            max_conceded = df_gk_ranked['goals_conceded_per_appearance'].max()
            df_gk_ranked['conceded_score'] = ((max_conceded - df_gk_ranked['goals_conceded_per_appearance']) / max_conceded * 100)

            # Composite score (weighted average)
            df_gk_ranked['composite_score'] = (
                df_gk_ranked['save_pct_score'] * 0.6 +
                df_gk_ranked['conceded_score'] * 0.4
            )

            top_ranked = df_gk_ranked.nlargest(10, 'composite_score')

            fig = px.bar(
                top_ranked,
                y='fullName',
                x='composite_score',
                orientation='h',
                color='composite_score',
                color_continuous_scale='RdYlGn',
                text='composite_score',
                labels={'composite_score': 'Overall Score', 'fullName': 'Goalkeeper'},
                title='Top 10 Goalkeepers - Overall Performance Score'
            )

            fig.update_layout(
                plot_bgcolor='rgba(0,0,0,0)',
                paper_bgcolor='rgba(0,0,0,0)',
                font=dict(color='white'),
                showlegend=False,
                height=450,
                yaxis={'categoryorder': 'total ascending'}
            )

            fig.update_traces(texttemplate='%{text:.1f}', textposition='outside')

            st.plotly_chart(fig, use_container_width=True)

            # Detailed rankings table
            st.markdown("#### Detailed Rankings")

            rankings_display = top_ranked[[
                'fullName', 'name', 'appearances_value', 'save_percentage',
                'goals_conceded_per_appearance', 'composite_score'
            ]].copy()

            rankings_display.columns = [
                'Goalkeeper', 'Team', 'Apps', 'Save %', 'Conceded/App', 'Score'
            ]

            rankings_display['Save %'] = rankings_display['Save %'].round(1)
            rankings_display['Conceded/App'] = rankings_display['Conceded/App'].round(2)
            rankings_display['Score'] = rankings_display['Score'].round(1)

            st.dataframe(rankings_display, use_container_width=True, hide_index=True)
