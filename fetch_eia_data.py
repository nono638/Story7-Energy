"""
EIA API Data Fetcher for State Energy Production

This script fetches LIVE data from the EIA API to get state-level
energy production data.

BEFORE RUNNING:
1. Register for a free API key at: https://www.eia.gov/opendata/
2. Replace 'YOUR_API_KEY_HERE' with your actual key

Usage:
    python fetch_eia_data.py

The script will:
1. Fetch state-level production data from EIA SEDS
2. Save the data to a CSV file
3. Generate an updated map with real data

API Documentation: https://www.eia.gov/opendata/documentation.php
"""

import requests
import pandas as pd
import json
from typing import Dict, List, Optional

# ============================================
# CONFIGURATION - UPDATE WITH YOUR API KEY
# ============================================
EIA_API_KEY = "YOUR_API_KEY_HERE"  # Get free key at https://www.eia.gov/opendata/
# ============================================


def fetch_seds_production_data(api_key: str) -> pd.DataFrame:
    """
    Fetches state-level energy production data from EIA SEDS API.
    
    Args:
        api_key: Your EIA API key
        
    Returns:
        DataFrame with state energy production data
    """
    
    base_url = "https://api.eia.gov/v2/seds/data/"
    
    # Production series codes from SEDS
    # Format: <Source><Type><Sector><Unit>
    # P = Production, B = Billion BTU
    production_codes = {
        'CLPRB': 'Coal Production (Billion BTU)',
        'NGMPB': 'Natural Gas Marketed Production (Billion BTU)',
        'PAPRB': 'Crude Oil Production (Billion BTU)',
        'NUEGB': 'Nuclear Electric Power (Billion BTU)',
        'REPRB': 'Renewable Energy Production (Billion BTU)',
        'TEPRB': 'Total Energy Production (Billion BTU)'
    }
    
    all_data = []
    
    for series_code, description in production_codes.items():
        print(f"Fetching {description}...")
        
        params = {
            'api_key': api_key,
            'frequency': 'annual',
            'data[0]': 'value',
            'facets[seriesId][]': series_code,
            'start': '2022',
            'end': '2023',
            'sort[0][column]': 'period',
            'sort[0][direction]': 'desc',
            'length': 100
        }
        
        try:
            response = requests.get(base_url, params=params)
            response.raise_for_status()
            data = response.json()
            
            if 'response' in data and 'data' in data['response']:
                for record in data['response']['data']:
                    all_data.append({
                        'state': record.get('stateId', ''),
                        'period': record.get('period', ''),
                        'series_id': series_code,
                        'series_description': description,
                        'value': float(record.get('value', 0)) if record.get('value') else 0,
                        'unit': record.get('unit', 'Billion BTU')
                    })
            else:
                print(f"  Warning: No data returned for {series_code}")
                
        except requests.exceptions.RequestException as e:
            print(f"  Error fetching {series_code}: {e}")
            continue
    
    df = pd.DataFrame(all_data)
    return df


def pivot_production_data(df: pd.DataFrame) -> pd.DataFrame:
    """
    Pivots the long-format data to wide format suitable for mapping.
    
    Args:
        df: Long-format DataFrame from API
        
    Returns:
        Wide-format DataFrame with one row per state
    """
    
    # Filter for most recent year
    latest_year = df['period'].max()
    df_latest = df[df['period'] == latest_year].copy()
    
    # Pivot to wide format
    pivot_df = df_latest.pivot_table(
        index='state',
        columns='series_id',
        values='value',
        aggfunc='sum'
    ).reset_index()
    
    # Rename columns
    column_mapping = {
        'CLPRB': 'coal_production',
        'NGMPB': 'natural_gas_production',
        'PAPRB': 'crude_oil_production',
        'NUEGB': 'nuclear_production',
        'REPRB': 'renewable_production',
        'TEPRB': 'total_production'
    }
    
    pivot_df = pivot_df.rename(columns=column_mapping)
    
    # Calculate percentages
    for col in ['coal_production', 'natural_gas_production', 'crude_oil_production', 
                'nuclear_production', 'renewable_production']:
        if col in pivot_df.columns:
            pivot_df[col.replace('_production', '_pct')] = (
                pivot_df[col] / pivot_df['total_production'] * 100
            ).round(1)
    
    # Add state names
    state_names = {
        'AL': 'Alabama', 'AK': 'Alaska', 'AZ': 'Arizona', 'AR': 'Arkansas',
        'CA': 'California', 'CO': 'Colorado', 'CT': 'Connecticut', 'DE': 'Delaware',
        'FL': 'Florida', 'GA': 'Georgia', 'HI': 'Hawaii', 'ID': 'Idaho',
        'IL': 'Illinois', 'IN': 'Indiana', 'IA': 'Iowa', 'KS': 'Kansas',
        'KY': 'Kentucky', 'LA': 'Louisiana', 'ME': 'Maine', 'MD': 'Maryland',
        'MA': 'Massachusetts', 'MI': 'Michigan', 'MN': 'Minnesota', 'MS': 'Mississippi',
        'MO': 'Missouri', 'MT': 'Montana', 'NE': 'Nebraska', 'NV': 'Nevada',
        'NH': 'New Hampshire', 'NJ': 'New Jersey', 'NM': 'New Mexico', 'NY': 'New York',
        'NC': 'North Carolina', 'ND': 'North Dakota', 'OH': 'Ohio', 'OK': 'Oklahoma',
        'OR': 'Oregon', 'PA': 'Pennsylvania', 'RI': 'Rhode Island', 'SC': 'South Carolina',
        'SD': 'South Dakota', 'TN': 'Tennessee', 'TX': 'Texas', 'UT': 'Utah',
        'VT': 'Vermont', 'VA': 'Virginia', 'WA': 'Washington', 'WV': 'West Virginia',
        'WI': 'Wisconsin', 'WY': 'Wyoming'
    }
    
    pivot_df['state_name'] = pivot_df['state'].map(state_names)
    
    return pivot_df


def fetch_consumption_data(api_key: str) -> pd.DataFrame:
    """
    Fetches state-level energy consumption data to calculate net position.
    
    Args:
        api_key: Your EIA API key
        
    Returns:
        DataFrame with consumption data
    """
    
    base_url = "https://api.eia.gov/v2/seds/data/"
    
    params = {
        'api_key': api_key,
        'frequency': 'annual',
        'data[0]': 'value',
        'facets[seriesId][]': 'TETCB',  # Total Energy Consumption
        'start': '2022',
        'end': '2023',
        'sort[0][column]': 'period',
        'sort[0][direction]': 'desc',
        'length': 100
    }
    
    try:
        response = requests.get(base_url, params=params)
        response.raise_for_status()
        data = response.json()
        
        consumption_data = []
        if 'response' in data and 'data' in data['response']:
            for record in data['response']['data']:
                consumption_data.append({
                    'state': record.get('stateId', ''),
                    'total_consumption': float(record.get('value', 0)) if record.get('value') else 0
                })
        
        return pd.DataFrame(consumption_data)
        
    except requests.exceptions.RequestException as e:
        print(f"Error fetching consumption data: {e}")
        return pd.DataFrame()


def main():
    """Main function to fetch and process EIA data."""
    
    if EIA_API_KEY == "YOUR_API_KEY_HERE":
        print("=" * 60)
        print("ERROR: Please update the EIA_API_KEY variable!")
        print()
        print("Steps:")
        print("1. Go to https://www.eia.gov/opendata/")
        print("2. Click 'Register' to get a free API key")
        print("3. Replace 'YOUR_API_KEY_HERE' in this script with your key")
        print("=" * 60)
        return
    
    print("Fetching EIA SEDS data...")
    print("=" * 60)
    
    # Fetch production data
    raw_df = fetch_seds_production_data(EIA_API_KEY)
    
    if raw_df.empty:
        print("No data retrieved. Check your API key and try again.")
        return
    
    print(f"\nRetrieved {len(raw_df)} records")
    
    # Pivot to wide format
    production_df = pivot_production_data(raw_df)
    
    # Fetch consumption data for net position calculation
    consumption_df = fetch_consumption_data(EIA_API_KEY)
    
    if not consumption_df.empty:
        # Merge and calculate net position
        production_df = production_df.merge(consumption_df, on='state', how='left')
        production_df['net_energy_position'] = (
            production_df['total_production'] - production_df['total_consumption']
        )
        production_df['import_dependency_pct'] = (
            (production_df['total_consumption'] - production_df['total_production']) / 
            production_df['total_consumption'] * 100
        ).clip(-100, 100).round(1)
    
    # Save to CSV
    output_file = 'eia_state_energy_data.csv'
    production_df.to_csv(output_file, index=False)
    print(f"\nData saved to: {output_file}")
    
    # Print summary
    print("\nTop 5 Energy Producers:")
    print(production_df.nlargest(5, 'total_production')[['state_name', 'total_production']])
    
    print("\nData ready for mapping!")
    print("You can now update state_energy_data.py with this live data")
    print("or use the CSV directly in your analysis.")


if __name__ == "__main__":
    main()
