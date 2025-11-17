"""
Match Commentary Page - Match commentary viewing and analysis
"""

import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go


def render(data, loader, selected_season):
    """
    Render the match commentary page

    Args:
        data: Dictionary containing all dataframes
        loader: UEFADataLoader instance
        selected_season: Selected season (2024, 2025, or None for all)
    """

    st.markdown("## 💬 Match Commentary")

    if data['commentary'].empty:
        st.warning("No commentary data available for the selected season.")
        return

    df_commentary = data['commentary']

    # Season info
    season_text = f"Season {selected_season}" if selected_season else "All Seasons"
    st.markdown(f"<div class='info-box'><p><strong>Viewing:</strong> {season_text} | <strong>Total Commentary Entries:</strong> {len(df_commentary):,}</p></div>",
                unsafe_allow_html=True)

    # Tabs for different views
    tab1, tab2, tab3 = st.tabs(["📋 Browse Matches", "🔍 Search Commentary", "📊 Commentary Statistics"])

    # TAB 1: Browse Matches
    with tab1:
        st.markdown("### 📋 Browse Match Commentary")

        # Get unique matches
        unique_matches = df_commentary[['seasonType', 'eventId']].drop_duplicates()

        st.markdown(f"**Total Matches Available:** {len(unique_matches)}")

        # Match selector
        match_options = [
            f"Season {row['seasonType']} - Event {row['eventId']}"
            for _, row in unique_matches.iterrows()
        ]

        selected_match = st.selectbox(
            "Select a match to view:",
            options=match_options,
            key="match_selector"
        )

        if selected_match:
            # Extract season and event ID from selection
            parts = selected_match.split(" - ")
            season_type = int(parts[0].replace("Season ", ""))
            event_id = int(parts[1].replace("Event ", ""))

            # Filter commentary for selected match
            match_commentary = df_commentary[
                (df_commentary['seasonType'] == season_type) &
                (df_commentary['eventId'] == event_id)
            ].sort_values('commentaryOrder')

            st.markdown(f"#### Match Details")
            col1, col2, col3 = st.columns(3)

            with col1:
                st.metric("Season Type", season_type)

            with col2:
                st.metric("Event ID", event_id)

            with col3:
                st.metric("Commentary Entries", len(match_commentary))

            st.markdown("---")

            # Display commentary timeline
            st.markdown("#### 📝 Commentary Timeline")

            # Filter options
            col1, col2 = st.columns(2)

            with col1:
                show_all = st.checkbox("Show all commentary", value=True, key="show_all_commentary")

            with col2:
                search_text = st.text_input("Search in commentary:", key="commentary_search")

            # Apply filters
            display_commentary = match_commentary.copy()

            if search_text:
                display_commentary = display_commentary[
                    display_commentary['commentaryText'].str.contains(search_text, case=False, na=False)
                ]

            if not show_all:
                display_commentary = display_commentary.head(50)

            # Display commentary
            st.markdown(f"**Showing {len(display_commentary)} of {len(match_commentary)} entries**")

            for _, row in display_commentary.iterrows():
                clock = row['clockDisplayValue'] if pd.notna(row['clockDisplayValue']) else "Pre-match"

                # Color code based on keywords
                bg_color = "#1E2130"
                border_color = "#034694"

                text = str(row['commentaryText'])

                # Highlight important events
                if any(word in text.lower() for word in ['goal', 'scored']):
                    border_color = "#00D084"  # Green for goals
                elif any(word in text.lower() for word in ['card', 'yellow', 'red']):
                    border_color = "#FFC107"  # Yellow for cards
                elif any(word in text.lower() for word in ['substitution', 'sub']):
                    border_color = "#00B2A9"  # Teal for subs

                st.markdown(f"""
                    <div style='background: {bg_color}; padding: 0.75rem; border-radius: 8px; margin-bottom: 0.5rem; border-left: 4px solid {border_color};'>
                        <strong style='color: #00B2A9;'>{clock}</strong>
                        <span style='color: #888; margin-left: 1rem;'>Order: {row['commentaryOrder']}</span><br>
                        <span style='color: white; margin-top: 0.5rem; display: block;'>{text}</span>
                    </div>
                """, unsafe_allow_html=True)

            # Commentary statistics for this match
            st.markdown("---")
            st.markdown("#### 📊 Match Commentary Statistics")

            col1, col2, col3 = st.columns(3)

            with col1:
                goal_mentions = match_commentary['commentaryText'].str.contains('goal', case=False, na=False).sum()
                st.metric("Goal Mentions", goal_mentions)

            with col2:
                card_mentions = match_commentary['commentaryText'].str.contains('card', case=False, na=False).sum()
                st.metric("Card Mentions", card_mentions)

            with col3:
                sub_mentions = match_commentary['commentaryText'].str.contains('substitution', case=False, na=False).sum()
                st.metric("Substitution Mentions", sub_mentions)

    # TAB 2: Search Commentary
    with tab2:
        st.markdown("### 🔍 Search Across All Matches")

        # Search options
        col1, col2 = st.columns(2)

        with col1:
            search_keyword = st.text_input("Search for keyword:", key="global_search")

        with col2:
            max_results = st.slider("Max results to show:", 10, 100, 50, key="max_results")

        if search_keyword:
            # Search across all commentary
            search_results = df_commentary[
                df_commentary['commentaryText'].str.contains(search_keyword, case=False, na=False)
            ].copy()

            st.markdown(f"**Found {len(search_results)} matches for '{search_keyword}'**")

            if not search_results.empty:
                # Show results
                display_results = search_results.head(max_results)

                for _, row in display_results.iterrows():
                    clock = row['clockDisplayValue'] if pd.notna(row['clockDisplayValue']) else "Pre-match"
                    text = str(row['commentaryText'])

                    # Highlight the search term
                    highlighted_text = text.replace(
                        search_keyword,
                        f"<mark style='background-color: #FFC107; color: black; padding: 2px 4px; border-radius: 3px;'>{search_keyword}</mark>"
                    )

                    st.markdown(f"""
                        <div style='background: #1E2130; padding: 0.75rem; border-radius: 8px; margin-bottom: 0.5rem; border-left: 4px solid #00B2A9;'>
                            <strong style='color: #00B2A9;'>Season {row['seasonType']} - Event {row['eventId']}</strong>
                            <span style='color: #888; margin-left: 1rem;'>{clock}</span><br>
                            <span style='color: white; margin-top: 0.5rem; display: block;'>{highlighted_text}</span>
                        </div>
                    """, unsafe_allow_html=True)

                # Statistics
                st.markdown("---")
                st.markdown("#### Search Statistics")

                col1, col2, col3 = st.columns(3)

                with col1:
                    unique_matches = search_results[['seasonType', 'eventId']].drop_duplicates()
                    st.metric("Matches with Keyword", len(unique_matches))

                with col2:
                    avg_per_match = len(search_results) / len(unique_matches) if len(unique_matches) > 0 else 0
                    st.metric("Avg Mentions/Match", f"{avg_per_match:.1f}")

                with col3:
                    st.metric("Total Mentions", len(search_results))
        else:
            st.info("Enter a keyword above to search across all match commentary.")

    # TAB 3: Commentary Statistics
    with tab3:
        st.markdown("### 📊 Commentary Statistics")

        # Overall statistics
        col1, col2, col3 = st.columns(3)

        with col1:
            total_matches = df_commentary[['seasonType', 'eventId']].drop_duplicates().shape[0]
            st.metric("Total Matches", total_matches)

        with col2:
            avg_commentary = len(df_commentary) / total_matches if total_matches > 0 else 0
            st.metric("Avg Entries/Match", f"{avg_commentary:.0f}")

        with col3:
            total_entries = len(df_commentary)
            st.metric("Total Entries", f"{total_entries:,}")

        st.markdown("---")

        # Commentary per match distribution
        st.markdown("### 📈 Commentary Distribution")

        match_counts = df_commentary.groupby(['seasonType', 'eventId']).size().reset_index(name='count')

        fig = px.histogram(
            match_counts,
            x='count',
            nbins=30,
            title='Distribution of Commentary Entries per Match',
            labels={'count': 'Number of Commentary Entries'},
            color_discrete_sequence=['#034694']
        )

        fig.update_layout(
            plot_bgcolor='rgba(0,0,0,0)',
            paper_bgcolor='rgba(0,0,0,0)',
            font=dict(color='white'),
            height=400
        )

        st.plotly_chart(fig, use_container_width=True)

        # Most mentioned keywords
        st.markdown("---")
        st.markdown("### 🔤 Most Common Keywords")

        keywords = ['goal', 'foul', 'corner', 'free kick', 'offside', 'yellow card', 'red card',
                   'substitution', 'penalty', 'shot', 'save', 'assist']

        keyword_counts = {}
        for keyword in keywords:
            count = df_commentary['commentaryText'].str.contains(keyword, case=False, na=False).sum()
            keyword_counts[keyword] = count

        keyword_df = pd.DataFrame(list(keyword_counts.items()), columns=['Keyword', 'Count'])
        keyword_df = keyword_df.sort_values('Count', ascending=False)

        fig = px.bar(
            keyword_df,
            x='Keyword',
            y='Count',
            color='Count',
            color_continuous_scale='Viridis',
            text='Count',
            title='Keyword Frequency in Commentary',
            labels={'Count': 'Mentions', 'Keyword': 'Keyword'}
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

        # Keyword breakdown table
        st.markdown("#### Keyword Breakdown")

        col1, col2 = st.columns(2)

        with col1:
            st.dataframe(
                keyword_df.head(6),
                use_container_width=True,
                hide_index=True
            )

        with col2:
            st.dataframe(
                keyword_df.tail(6),
                use_container_width=True,
                hide_index=True
            )

        # Note about sentiment analysis
        st.markdown("---")
        st.info("""
            **Note:** Sentiment analysis on match commentary can be implemented using NLP libraries
            like transformers. This would provide insights into the emotional tone of commentary
            throughout matches. For performance reasons, this feature is not currently active but
            can be added using the code from the original Jupyter notebook.
        """)
