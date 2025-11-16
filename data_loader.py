"""
Data loading and preprocessing module for UEFA Champions League Dashboard
"""

import pandas as pd
import numpy as np
from pathlib import Path


class UEFADataLoader:
    """
    Handles loading and preprocessing of UEFA Champions League data
    """

    def __init__(self, data_dir=None):
        """
        Initialize the data loader

        Args:
            data_dir: Directory containing the CSV files. Defaults to current directory.
        """
        self.data_dir = Path(data_dir) if data_dir else Path(__file__).parent
        self.df_final = None
        self.df_teams = None
        self.df_players = None
        self.df_commentary = None

    def load_all_data(self, season=None):
        """
        Load all datasets and merge them

        Args:
            season: Specific season to load (2024 or 2025). If None, loads all seasons.

        Returns:
            dict: Dictionary containing all processed dataframes
        """
        # Load base data
        self.df_teams = self._load_teams()
        self.df_players = self._load_players()

        # Load player stats (supports multiple seasons)
        player_stats_df = self._load_player_stats(season)

        # Merge data
        self.df_final = self._merge_data(player_stats_df)

        # Load commentary data
        self.df_commentary = self._load_commentary(season)

        return {
            'final': self.df_final,
            'teams': self.df_teams,
            'players': self.df_players,
            'commentary': self.df_commentary
        }

    def _load_teams(self):
        """Load and preprocess teams data"""
        try:
            df = pd.read_csv(self.data_dir / 'teams.csv')
            return df[['teamId', 'name', 'abbreviation']].astype({'teamId': int})
        except FileNotFoundError:
            print("Warning: teams.csv not found")
            return pd.DataFrame(columns=['teamId', 'name', 'abbreviation'])

    def _load_players(self):
        """Load and preprocess players data"""
        try:
            df = pd.read_csv(self.data_dir / 'players.csv', low_memory=False)
            return df[['athleteId', 'firstName', 'lastName', 'fullName']].astype({'athleteId': int})
        except FileNotFoundError:
            print("Warning: players.csv not found")
            return pd.DataFrame(columns=['athleteId', 'firstName', 'lastName', 'fullName'])

    def _load_player_stats(self, season=None):
        """
        Load player statistics for specified season(s)

        Args:
            season: Specific season (2024 or 2025) or None for all seasons

        Returns:
            pd.DataFrame: Combined player statistics
        """
        stats_dfs = []

        # Determine which files to load
        if season is None:
            files = ['playerStats_2024_UEFA_CHAMPIONS.csv', 'playerStats_2025_UEFA_CHAMPIONS.csv']
        elif season == 2024:
            files = ['playerStats_2024_UEFA_CHAMPIONS.csv']
        elif season == 2025:
            files = ['playerStats_2025_UEFA_CHAMPIONS.csv']
        else:
            files = []

        for file in files:
            try:
                df = pd.read_csv(self.data_dir / file)
                df['athleteId'] = df['athleteId'].astype(int)
                df['teamId'] = df['teamId'].astype(int)
                stats_dfs.append(df)
            except FileNotFoundError:
                print(f"Warning: {file} not found")

        if stats_dfs:
            return pd.concat(stats_dfs, ignore_index=True)
        else:
            return pd.DataFrame()

    def _merge_data(self, player_stats_df):
        """
        Merge player stats with player and team information

        Args:
            player_stats_df: DataFrame with player statistics

        Returns:
            pd.DataFrame: Merged dataframe with all information
        """
        if player_stats_df.empty:
            return pd.DataFrame()

        # Merge with players
        df_with_players = player_stats_df.merge(
            self.df_players[["athleteId", "fullName"]],
            on="athleteId",
            how="left"
        )

        # Merge with teams
        df_final = df_with_players.merge(
            self.df_teams[["teamId", "name", "abbreviation"]],
            on="teamId",
            how="left"
        )

        # Reorder columns to have fullName and team name first
        first_col = df_final.columns[0]
        new_order = [first_col, "fullName", "name"] + [
            c for c in df_final.columns
            if c not in [first_col, "fullName", "name"]
        ]
        df_final = df_final[new_order]

        # Add calculated metrics
        df_final = self._add_calculated_metrics(df_final)

        return df_final

    def _add_calculated_metrics(self, df):
        """
        Add calculated metrics to the dataframe

        Args:
            df: DataFrame with basic statistics

        Returns:
            pd.DataFrame: DataFrame with added calculated metrics
        """
        # Goals conceded per appearance
        df['goals_conceded_per_appearance'] = df.apply(
            lambda row: row['goalsConceded_value'] / row['appearances_value']
            if row['appearances_value'] != 0 else 0,
            axis=1
        )

        # Goals saved per shots faced (for goalkeepers)
        df['save_percentage'] = df.apply(
            lambda row: (row['saves_value'] / row['shotsFaced_value'] * 100)
            if row['shotsFaced_value'] > 0 else 0,
            axis=1
        )

        # Goals per appearance
        df['goals_per_appearance'] = df.apply(
            lambda row: row['totalGoals_value'] / row['appearances_value']
            if row['appearances_value'] != 0 else 0,
            axis=1
        )

        # Assists per appearance
        df['assists_per_appearance'] = df.apply(
            lambda row: row['goalAssists_value'] / row['appearances_value']
            if row['appearances_value'] != 0 else 0,
            axis=1
        )

        # Shot accuracy
        df['shot_accuracy'] = df.apply(
            lambda row: (row['shotsOnTarget_value'] / row['totalShots_value'] * 100)
            if row['totalShots_value'] > 0 else 0,
            axis=1
        )

        return df

    def _load_commentary(self, season=None):
        """
        Load match commentary data

        Args:
            season: Specific season (2024 or 2025) or None for all seasons

        Returns:
            pd.DataFrame: Commentary data
        """
        commentary_dfs = []

        # Determine which files to load
        if season is None:
            files = ['commentary_2024_UEFA_CHAMPIONS.csv', 'commentary_2025_UEFA_CHAMPIONS.csv']
        elif season == 2024:
            files = ['commentary_2024_UEFA_CHAMPIONS.csv']
        elif season == 2025:
            files = ['commentary_2025_UEFA_CHAMPIONS.csv']
        else:
            files = []

        for file in files:
            try:
                df = pd.read_csv(self.data_dir / file)
                commentary_dfs.append(df)
            except FileNotFoundError:
                print(f"Warning: {file} not found")

        if commentary_dfs:
            return pd.concat(commentary_dfs, ignore_index=True)
        else:
            return pd.DataFrame()

    def get_team_performance(self):
        """
        Calculate team-level performance metrics

        Returns:
            pd.DataFrame: Team performance statistics
        """
        if self.df_final is None or self.df_final.empty:
            return pd.DataFrame()

        team_stats = self.df_final.groupby('name').agg(
            total_goals_scored=('totalGoals_value', 'sum'),
            total_assists=('goalAssists_value', 'sum'),
            total_matches_played=('appearances_value', 'sum'),
            total_goals_conceded=('goalsConceded_value', 'sum'),
            total_shots=('totalShots_value', 'sum'),
            total_shots_on_target=('shotsOnTarget_value', 'sum'),
            total_saves=('saves_value', 'sum'),
            total_yellow_cards=('yellowCards_value', 'sum'),
            total_red_cards=('redCards_value', 'sum'),
        ).reset_index()

        # Add calculated metrics
        team_stats['goals_per_match'] = team_stats.apply(
            lambda row: row['total_goals_scored'] / row['total_matches_played']
            if row['total_matches_played'] != 0 else 0,
            axis=1
        )

        team_stats['goals_conceded_per_match'] = team_stats.apply(
            lambda row: row['total_goals_conceded'] / row['total_matches_played']
            if row['total_matches_played'] != 0 else 0,
            axis=1
        )

        team_stats['shot_accuracy'] = team_stats.apply(
            lambda row: (row['total_shots_on_target'] / row['total_shots'] * 100)
            if row['total_shots'] > 0 else 0,
            axis=1
        )

        return team_stats

    def get_available_seasons(self):
        """
        Get list of available seasons in the data

        Returns:
            list: List of available seasons
        """
        if self.df_final is None or self.df_final.empty:
            return []

        return sorted(self.df_final['year'].unique().tolist())


# Convenience function
def load_uefa_data(data_dir=None, season=None):
    """
    Convenience function to load all UEFA data

    Args:
        data_dir: Directory containing CSV files
        season: Specific season to load (2024 or 2025) or None for all

    Returns:
        dict: Dictionary containing all dataframes
    """
    loader = UEFADataLoader(data_dir)
    return loader.load_all_data(season)
