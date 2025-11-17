# UEFA Champions League Analytics Dashboard ⚽

A comprehensive, professional analytics dashboard for UEFA Champions League player and team performance data built with Streamlit.

![Python](https://img.shields.io/badge/python-3.11+-blue.svg)
![Streamlit](https://img.shields.io/badge/streamlit-1.28+-red.svg)
![License](https://img.shields.io/badge/license-MIT-green.svg)

## Features

### ✅ 1. Overview Dashboard
- Key performance metrics cards
- Top 10 goal scorers and assist providers
- Team performance highlights
- Summary statistics tables

### ✅ 2. Player Statistics
- **Top Performers**: Dynamic rankings by various metrics
- **Player Comparison**: Head-to-head player analysis
- **Player Search**: Advanced filtering and search functionality
- **Statistical Distribution**: Visualize player metric distributions

### ✅ 3. Team Analysis
- **Team Performance**: Comprehensive team-level metrics
- **Team Comparison**: Side-by-side team comparisons
- **Attacking Stats**: Goals, assists, shot accuracy analysis
- **Defensive Stats**: Goals conceded, saves, disciplinary records

### ✅ 4. Goalkeeper Analysis
- **Top Goalkeepers**: Rankings by saves and save percentage
- **Performance Metrics**: Filterable goalkeeper statistics
- **Statistical Analysis**: Team-level goalkeeper performance
- **Composite Rankings**: Overall goalkeeper performance scores

### ✅ 5. Match Commentary
- **Browse Matches**: View commentary timeline for specific matches
- **Search Commentary**: Search across all match commentary
- **Commentary Statistics**: Keyword frequency and match statistics

### ✅ 6. Advanced Analytics
- **Correlation Analysis**: Interactive correlation heatmaps
- **Statistical Insights**: Detailed metric distributions and percentiles
- **Custom Analysis**: Create custom scatter plots
- **Data Export**: Download filtered data as CSV

## Installation

### Prerequisites
- Python 3.11 or higher
- pip package manager

### Setup Instructions

1. **Clone the repository:**
```bash
git clone https://github.com/spattnaik1998/Sports-Dashboard.git
cd Sports-Dashboard
```

2. **Install required dependencies:**
```bash
pip install -r requirements.txt
```

3. **Verify data files are present:**
Ensure the following CSV files are in the project directory:
- `playerStats_2024_UEFA_CHAMPIONS.csv`
- `playerStats_2025_UEFA_CHAMPIONS.csv`
- `teams.csv`
- `players.csv`
- `commentary_2024_UEFA_CHAMPIONS.csv`
- `commentary_2025_UEFA_CHAMPIONS.csv`

## Running the Dashboard

To start the dashboard, run:

```bash
streamlit run app.py
```

The dashboard will automatically open in your default web browser at `http://localhost:8501`

### Alternative: Specify Port

```bash
streamlit run app.py --server.port 8080
```

## Project Structure

```
Data_Science_Project/
├── app.py                          # Main Streamlit application
├── data_loader.py                  # Data loading and preprocessing
├── config.py                       # Configuration and styling constants
├── requirements.txt                # Python dependencies
├── test_data_loader.py            # Data loader testing script
├── .gitignore                      # Git ignore rules
├── README.md                       # This file
├── pages/                          # Dashboard pages
│   ├── __init__.py
│   ├── overview.py                 # Overview/home page
│   ├── player_stats.py             # Player statistics page
│   ├── team_analysis.py            # Team analysis page
│   ├── goalkeeper_analysis.py      # Goalkeeper analysis page
│   ├── match_commentary.py         # Match commentary page
│   └── advanced_analytics.py       # Advanced analytics page
└── [CSV data files]
```

## Features Overview

### Season Filtering
Use the sidebar to filter data by:
- All Seasons (combined 2024 & 2025)
- Season 2024
- Season 2025

### Navigation
Navigate between different analysis sections using the sidebar:
- 🏠 Overview
- 👤 Player Statistics
- 🏆 Team Analysis
- 🧤 Goalkeeper Analysis
- 💬 Match Commentary
- 📊 Advanced Analytics

### Professional Styling
- UEFA-inspired color scheme (Blue #034694, Teal #00B2A9)
- Dark mode optimized
- Responsive layout
- Interactive Plotly visualizations

## Technologies Used

- **Python 3.11+**
- **Streamlit**: Web application framework
- **Pandas**: Data manipulation and analysis
- **NumPy**: Numerical computations
- **Plotly**: Interactive visualizations
- **Matplotlib & Seaborn**: Statistical visualizations

## Data Schema

### Player Statistics
- Player demographics (name, team)
- Performance metrics (goals, assists, shots)
- Disciplinary records (cards)
- Goalkeeper stats (saves, goals conceded)
- Calculated metrics (save %, shot accuracy)

### Team Data
- Team information
- Aggregated performance metrics
- Goals per match ratios

### Match Commentary
- Play-by-play commentary
- Event timestamps
- Match identifiers

## Testing

Test the data loader functionality:

```bash
python test_data_loader.py
```

Expected output:
```
================================================================================
UEFA Champions League Data Loader Test
================================================================================
...
[OK] All tests passing
================================================================================
```

## Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## License

This project is for educational and analytical purposes.

## Author

**Data Science Project** - UEFA Champions League Analytics

## Acknowledgments

- Data sourced from UEFA Champions League matches
- Built with Streamlit framework
- Visualizations powered by Plotly
