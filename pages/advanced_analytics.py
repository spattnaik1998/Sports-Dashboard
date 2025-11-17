"""
Advanced Analytics Page - Statistical correlations and deep insights
"""

import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import plotly.figure_factory as ff
import numpy as np


def render(data, loader, selected_season):
    """
    Render the advanced analytics page

    Args:
        data: Dictionary containing all dataframes
        loader: UEFADataLoader instance
        selected_season: Selected season (2024, 2025, or None for all)
    """

    st.markdown("## 📊 Advanced Analytics")

    if data['final'].empty:
        st.warning("No data available for the selected season.")
        return

    df = data['final']

    # Season info
    season_text = f"Season {selected_season}" if selected_season else "All Seasons"
    st.markdown(f"<div class='info-box'><p><strong>Viewing:</strong> {season_text}</p></div>",
                unsafe_allow_html=True)

    # Tabs for different analyses
    tab1, tab2, tab3 = st.tabs(["🔗 Correlation Analysis", "📈 Statistical Insights", "🎯 Custom Analysis"])

    # TAB 1: Correlation Analysis
    with tab1:
        st.markdown("### 🔗 Correlation Matrix Analysis")

        st.info("Explore correlations between different performance metrics to identify patterns and relationships.")

        # Select numerical columns for correlation
        numerical_cols = df.select_dtypes(include=['int64', 'float64']).columns.tolist()

        # Remove IDs and other non-metric columns
        exclude_cols = ['seasonType', 'year', 'teamId', 'athleteId']
        metric_cols = [col for col in numerical_cols if col not in exclude_cols]

        # Correlation matrix options
        col1, col2 = st.columns(2)

        with col1:
            selected_metrics = st.multiselect(
                "Select metrics for correlation:",
                options=metric_cols,
                default=[
                    'totalGoals_value', 'goalAssists_value', 'totalShots_value',
                    'shotsOnTarget_value', 'appearances_value'
                ][:min(8, len(metric_cols))],
                key="correlation_metrics"
            )

        with col2:
            corr_method = st.selectbox(
                "Correlation Method:",
                options=['pearson', 'spearman', 'kendall'],
                index=0,
                key="corr_method"
            )

        if selected_metrics and len(selected_metrics) >= 2:
            # Calculate correlation matrix
            corr_matrix = df[selected_metrics].corr(method=corr_method)

            # Create heatmap
            fig = go.Figure(data=go.Heatmap(
                z=corr_matrix.values,
                x=corr_matrix.columns,
                y=corr_matrix.columns,
                colorscale='RdBu_r',
                zmid=0,
                text=corr_matrix.values,
                texttemplate='%{text:.2f}',
                textfont={"size": 10},
                colorbar=dict(title="Correlation")
            ))

            fig.update_layout(
                title='Correlation Heatmap',
                plot_bgcolor='rgba(0,0,0,0)',
                paper_bgcolor='rgba(0,0,0,0)',
                font=dict(color='white'),
                height=600,
                xaxis_tickangle=-45
            )

            st.plotly_chart(fig, use_container_width=True)

            # Top correlations
            st.markdown("---")
            st.markdown("### 🔝 Strongest Correlations")

            # Get all correlations and sort
            corr_pairs = []
            for i in range(len(corr_matrix.columns)):
                for j in range(i+1, len(corr_matrix.columns)):
                    corr_pairs.append({
                        'Metric 1': corr_matrix.columns[i],
                        'Metric 2': corr_matrix.columns[j],
                        'Correlation': corr_matrix.iloc[i, j]
                    })

            corr_df = pd.DataFrame(corr_pairs)
            corr_df['Abs_Correlation'] = corr_df['Correlation'].abs()
            corr_df = corr_df.sort_values('Abs_Correlation', ascending=False)

            col1, col2 = st.columns(2)

            with col1:
                st.markdown("#### Strongest Positive Correlations")
                top_positive = corr_df[corr_df['Correlation'] > 0].head(5)
                st.dataframe(
                    top_positive[['Metric 1', 'Metric 2', 'Correlation']],
                    use_container_width=True,
                    hide_index=True
                )

            with col2:
                st.markdown("#### Strongest Negative Correlations")
                top_negative = corr_df[corr_df['Correlation'] < 0].head(5)
                st.dataframe(
                    top_negative[['Metric 1', 'Metric 2', 'Correlation']],
                    use_container_width=True,
                    hide_index=True
                )

        else:
            st.warning("Please select at least 2 metrics to calculate correlations.")

    # TAB 2: Statistical Insights
    with tab2:
        st.markdown("### 📈 Statistical Insights")

        # Metric selector
        stat_metric = st.selectbox(
            "Select metric to analyze:",
            options=metric_cols,
            index=metric_cols.index('totalGoals_value') if 'totalGoals_value' in metric_cols else 0,
            key="stat_metric"
        )

        if stat_metric:
            metric_data = df[stat_metric].dropna()

            # Summary statistics
            col1, col2, col3, col4, col5 = st.columns(5)

            with col1:
                st.metric("Mean", f"{metric_data.mean():.2f}")

            with col2:
                st.metric("Median", f"{metric_data.median():.2f}")

            with col3:
                st.metric("Std Dev", f"{metric_data.std():.2f}")

            with col4:
                st.metric("Min", f"{metric_data.min():.2f}")

            with col5:
                st.metric("Max", f"{metric_data.max():.2f}")

            st.markdown("---")

            # Distribution and box plot
            col1, col2 = st.columns(2)

            with col1:
                # Distribution histogram
                fig = px.histogram(
                    metric_data,
                    nbins=30,
                    title=f'Distribution of {stat_metric}',
                    labels={'value': stat_metric, 'count': 'Frequency'},
                    color_discrete_sequence=['#034694']
                )

                fig.update_layout(
                    plot_bgcolor='rgba(0,0,0,0)',
                    paper_bgcolor='rgba(0,0,0,0)',
                    font=dict(color='white'),
                    height=400,
                    showlegend=False
                )

                st.plotly_chart(fig, use_container_width=True)

            with col2:
                # Box plot
                fig = go.Figure(data=[go.Box(
                    y=metric_data,
                    name=stat_metric,
                    marker_color='#00B2A9',
                    boxmean='sd'
                )])

                fig.update_layout(
                    title=f'Box Plot of {stat_metric}',
                    plot_bgcolor='rgba(0,0,0,0)',
                    paper_bgcolor='rgba(0,0,0,0)',
                    font=dict(color='white'),
                    height=400,
                    showlegend=False
                )

                st.plotly_chart(fig, use_container_width=True)

            # Percentiles
            st.markdown("---")
            st.markdown("### 📊 Percentile Analysis")

            percentiles = [10, 25, 50, 75, 90, 95, 99]
            percentile_values = [np.percentile(metric_data, p) for p in percentiles]

            percentile_df = pd.DataFrame({
                'Percentile': [f"{p}th" for p in percentiles],
                'Value': percentile_values
            })

            col1, col2 = st.columns([1, 1])

            with col1:
                st.dataframe(percentile_df, use_container_width=True, hide_index=True)

            with col2:
                fig = px.bar(
                    percentile_df,
                    x='Percentile',
                    y='Value',
                    color='Value',
                    color_continuous_scale='Viridis',
                    text='Value',
                    title=f'Percentile Values for {stat_metric}'
                )

                fig.update_layout(
                    plot_bgcolor='rgba(0,0,0,0)',
                    paper_bgcolor='rgba(0,0,0,0)',
                    font=dict(color='white'),
                    showlegend=False,
                    height=350
                )

                fig.update_traces(texttemplate='%{text:.2f}', textposition='outside')

                st.plotly_chart(fig, use_container_width=True)

    # TAB 3: Custom Analysis
    with tab3:
        st.markdown("### 🎯 Custom Metric Analysis")

        st.info("Create custom scatter plots to explore relationships between any two metrics.")

        col1, col2, col3 = st.columns(3)

        with col1:
            x_metric = st.selectbox(
                "X-axis metric:",
                options=metric_cols,
                index=metric_cols.index('totalShots_value') if 'totalShots_value' in metric_cols else 0,
                key="x_metric"
            )

        with col2:
            y_metric = st.selectbox(
                "Y-axis metric:",
                options=metric_cols,
                index=metric_cols.index('totalGoals_value') if 'totalGoals_value' in metric_cols else 1,
                key="y_metric"
            )

        with col3:
            color_metric = st.selectbox(
                "Color by:",
                options=['None'] + metric_cols,
                index=0,
                key="color_metric"
            )

        # Filters
        col1, col2 = st.columns(2)

        with col1:
            min_appearances_custom = st.number_input(
                "Min appearances:",
                min_value=0,
                value=3,
                key="min_app_custom"
            )

        with col2:
            show_names = st.checkbox("Show player names", value=False, key="show_names")

        # Filter data
        df_filtered = df[df['appearances_value'] >= min_appearances_custom].copy()

        if not df_filtered.empty:
            # Create scatter plot
            hover_data = ['fullName', 'name', x_metric, y_metric]
            if color_metric != 'None':
                hover_data.append(color_metric)

            fig = px.scatter(
                df_filtered,
                x=x_metric,
                y=y_metric,
                color=color_metric if color_metric != 'None' else None,
                size='appearances_value',
                hover_data=hover_data,
                labels={
                    x_metric: x_metric.replace('_', ' ').title(),
                    y_metric: y_metric.replace('_', ' ').title()
                },
                title=f'{y_metric} vs {x_metric}',
                color_continuous_scale='Viridis' if color_metric != 'None' else None
            )

            # Add text labels if requested
            if show_names and len(df_filtered) <= 50:
                fig.update_traces(
                    text=df_filtered['fullName'],
                    textposition='top center',
                    textfont=dict(size=8)
                )

            fig.update_layout(
                plot_bgcolor='rgba(0,0,0,0)',
                paper_bgcolor='rgba(0,0,0,0)',
                font=dict(color='white'),
                height=600
            )

            st.plotly_chart(fig, use_container_width=True)

            # Correlation between selected metrics
            if x_metric != y_metric:
                correlation = df_filtered[[x_metric, y_metric]].corr().iloc[0, 1]

                st.markdown(f"""
                    <div style='background: linear-gradient(135deg, #034694 0%, #00B2A9 100%); padding: 1rem; border-radius: 10px; text-align: center; margin-top: 1rem;'>
                        <h4 style='color: white; margin: 0;'>Correlation Coefficient</h4>
                        <p style='color: white; font-size: 2rem; font-weight: 700; margin: 0.5rem 0;'>{correlation:.3f}</p>
                        <p style='color: rgba(255,255,255,0.8); margin: 0; font-size: 0.9rem;'>
                            {get_correlation_interpretation(correlation)}
                        </p>
                    </div>
                """, unsafe_allow_html=True)

        else:
            st.warning("No data available with the selected filters.")

        # Data export
        st.markdown("---")
        st.markdown("### 💾 Data Export")

        st.info("Export filtered data for external analysis.")

        export_metrics = st.multiselect(
            "Select columns to export:",
            options=['fullName', 'name'] + metric_cols,
            default=['fullName', 'name', 'totalGoals_value', 'goalAssists_value'],
            key="export_metrics"
        )

        if export_metrics:
            export_df = df_filtered[export_metrics].copy()

            csv = export_df.to_csv(index=False)

            st.download_button(
                label="⬇️ Download CSV",
                data=csv,
                file_name=f"uefa_data_{season_text.replace(' ', '_')}.csv",
                mime="text/csv"
            )

            st.markdown(f"**Preview** (first 10 rows of {len(export_df)} total):")
            st.dataframe(export_df.head(10), use_container_width=True, hide_index=True)


def get_correlation_interpretation(corr):
    """Get interpretation of correlation coefficient"""
    abs_corr = abs(corr)

    if abs_corr >= 0.9:
        strength = "Very Strong"
    elif abs_corr >= 0.7:
        strength = "Strong"
    elif abs_corr >= 0.5:
        strength = "Moderate"
    elif abs_corr >= 0.3:
        strength = "Weak"
    else:
        strength = "Very Weak"

    direction = "Positive" if corr > 0 else "Negative"

    return f"{strength} {direction} Correlation"
