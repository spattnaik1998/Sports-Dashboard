"""
Test script to verify data loading functionality
"""

from data_loader import UEFADataLoader


def test_data_loader():
    """Test the data loader functionality"""

    print("=" * 80)
    print("UEFA Champions League Data Loader Test")
    print("=" * 80)

    # Initialize the loader
    loader = UEFADataLoader()

    print("\n1. Loading all data...")
    data = loader.load_all_data()

    # Test final dataframe
    print("\n2. Testing merged player statistics:")
    if data['final'] is not None and not data['final'].empty:
        print(f"   [OK] Shape: {data['final'].shape}")
        print(f"   [OK] Columns: {list(data['final'].columns)}")
        print(f"   [OK] Available seasons: {loader.get_available_seasons()}")
        print(f"\n   First 3 rows:")
        print(data['final'].head(3))
    else:
        print("   [FAIL] Failed to load player statistics")

    # Test teams
    print("\n3. Testing teams data:")
    if data['teams'] is not None and not data['teams'].empty:
        print(f"   [OK] Number of teams: {len(data['teams'])}")
        print(f"   [OK] Sample teams: {data['teams']['name'].head(5).tolist()}")
    else:
        print("   [FAIL] Failed to load teams data")

    # Test players
    print("\n4. Testing players data:")
    if data['players'] is not None and not data['players'].empty:
        print(f"   [OK] Number of players: {len(data['players'])}")
        print(f"   [OK] Sample players: {data['players']['fullName'].head(5).tolist()}")
    else:
        print("   [FAIL] Failed to load players data")

    # Test commentary
    print("\n5. Testing commentary data:")
    if data['commentary'] is not None and not data['commentary'].empty:
        print(f"   [OK] Number of commentary entries: {len(data['commentary'])}")
        print(f"   [OK] Columns: {list(data['commentary'].columns)}")
    else:
        print("   [FAIL] Failed to load commentary data")

    # Test team performance
    print("\n6. Testing team performance calculations:")
    team_perf = loader.get_team_performance()
    if not team_perf.empty:
        print(f"   [OK] Teams analyzed: {len(team_perf)}")
        print(f"   [OK] Metrics available: {list(team_perf.columns)}")
        print(f"\n   Top 3 teams by goals per match:")
        top_teams = team_perf.nlargest(3, 'goals_per_match')[['name', 'goals_per_match', 'total_goals_scored']]
        print(top_teams)
    else:
        print("   [FAIL] Failed to calculate team performance")

    # Test season-specific loading
    print("\n7. Testing season-specific data loading:")
    loader_2024 = UEFADataLoader()
    data_2024 = loader_2024.load_all_data(season=2024)
    if not data_2024['final'].empty:
        print(f"   [OK] 2024 Season - Records: {len(data_2024['final'])}")
    else:
        print("   [FAIL] No data for 2024 season")

    loader_2025 = UEFADataLoader()
    data_2025 = loader_2025.load_all_data(season=2025)
    if not data_2025['final'].empty:
        print(f"   [OK] 2025 Season - Records: {len(data_2025['final'])}")
    else:
        print("   [INFO] No data for 2025 season (this is normal if file doesn't exist)")

    print("\n" + "=" * 80)
    print("Test completed!")
    print("=" * 80)


if __name__ == "__main__":
    test_data_loader()
