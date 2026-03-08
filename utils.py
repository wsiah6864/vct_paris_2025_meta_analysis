# -*- coding: utf-8 -*-
"""
Created on Sat Mar  7 22:19:47 2026

@author: Wenxiang Xia
"""

import pandas as pd

def load_and_clean_map_stats(filepath):
    """
    Loads the map dataset and cleans the percentage columns.
    """
    df = pd.read_csv(filepath)
    
    # Key columns to clean according to the data dictionary
    cols_to_clean = ['attack_win_percent', 'defense_win_percent']
    
    for col in cols_to_clean:
        # Check if the column is of text/object type to clean it
        if df[col].dtype == object:
            df[col] = df[col].str.replace('%', '').astype(float)
            
    return df


def get_map_popularity(filepath):
    """
    Loads map statistics and returns ordered popularity.
    """
    df = pd.read_csv(filepath)
    # Select only the columns of interest and sort from highest to lowest
    popularity_df = df[['map_name', 'times_played']].sort_values(by='times_played', ascending=False)
    return popularity_df


def calculate_pick_advantage(filepath):
    """
    Calculates the win rate of teams on the maps they pick themselves.
    """
    df = pd.read_csv(filepath)
    
    # Filter out tiebreaker maps ('Decider') or null values, as no one picked them directly
    picks = df[df['picked_by'].notna() & (df['picked_by'] != 'Decider')].copy()
    
    # Create a new boolean column: Is the winner the same as the one who picked?
    picks['pick_won'] = picks['winner'] == picks['picked_by']
    
    # Calculate the overall win percentage
    win_rate = picks['pick_won'].mean() * 100
    
    # Group to see the breakdown of wins vs losses on picked maps
    summary = picks['pick_won'].value_counts(normalize=True) * 100
    
    return win_rate, summary


def get_agent_utilization(filepath):
    """
    Loads agent statistics and prepares the matrix for the heatmap.
    """
    df = pd.read_csv(filepath)
    
    # Clean percentage symbols in all numerical columns
    for col in df.columns:
        if col != 'agent_name' and df[col].dtype == object:
            df[col] = df[col].str.replace('%', '').astype(float)
            
    # Set the agent name as the table index
    df.set_index('agent_name', inplace=True)
    
    return df


def get_team_agent_picks(filepath, team_name):
    """
    Calculates the agent usage percentage for a specific team on a 0-100% scale,
    filtering grouped data.
    """
    df = pd.read_csv(filepath)
    
    # 1. Filter by team and EXCLUSIVELY by individual map statistics
    team_df = df[(df['player_team'] == team_name) & (df['stat_type'] == 'map')]
    
    # 2. Calculate total maps played
    total_maps_played = len(team_df) / 5
    
    # 3. Calculate the actual pick rate (0% to 100%)
    agent_counts = team_df['agent'].value_counts()
    team_meta = (agent_counts / total_maps_played * 100).reset_index()
    team_meta.columns = ['agent_name', 'team_utilization']
    
    return team_meta