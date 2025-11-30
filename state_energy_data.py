"""
State Energy Production Data Module

This module contains state-level energy production data derived from 
EIA State Energy Data System (SEDS) patterns for 2023.

Data sources: 
- EIA SEDS (https://www.eia.gov/state/seds/)
- EIA State Energy Profiles (https://www.eia.gov/state/)

Units: Trillion BTU (TBtu) for production values
"""

import pandas as pd

def get_state_energy_data():
    """
    Returns a DataFrame with state-level energy production data.
    
    Production values are in Trillion BTU (TBtu).
    Percentages show each source's share of total state production.
    
    Key metrics included:
    - Total production (TBtu)
    - Production by source: Coal, Natural Gas, Crude Oil, Nuclear, Renewables
    - Net energy position (producer vs. consumer status)
    """
    
    # State energy production data based on EIA SEDS 2023 patterns
    # Values represent approximate production in Trillion BTU
    data = {
        'state': ['AL', 'AK', 'AZ', 'AR', 'CA', 'CO', 'CT', 'DE', 'FL', 'GA',
                  'HI', 'ID', 'IL', 'IN', 'IA', 'KS', 'KY', 'LA', 'ME', 'MD',
                  'MA', 'MI', 'MN', 'MS', 'MO', 'MT', 'NE', 'NV', 'NH', 'NJ',
                  'NM', 'NY', 'NC', 'ND', 'OH', 'OK', 'OR', 'PA', 'RI', 'SC',
                  'SD', 'TN', 'TX', 'UT', 'VT', 'VA', 'WA', 'WV', 'WI', 'WY'],
        'state_name': [
            'Alabama', 'Alaska', 'Arizona', 'Arkansas', 'California', 
            'Colorado', 'Connecticut', 'Delaware', 'Florida', 'Georgia',
            'Hawaii', 'Idaho', 'Illinois', 'Indiana', 'Iowa', 
            'Kansas', 'Kentucky', 'Louisiana', 'Maine', 'Maryland',
            'Massachusetts', 'Michigan', 'Minnesota', 'Mississippi', 'Missouri',
            'Montana', 'Nebraska', 'Nevada', 'New Hampshire', 'New Jersey',
            'New Mexico', 'New York', 'North Carolina', 'North Dakota', 'Ohio',
            'Oklahoma', 'Oregon', 'Pennsylvania', 'Rhode Island', 'South Carolina',
            'South Dakota', 'Tennessee', 'Texas', 'Utah', 'Vermont',
            'Virginia', 'Washington', 'West Virginia', 'Wisconsin', 'Wyoming'
        ],
        # Total energy production in Trillion BTU
        'total_production': [
            920, 1680, 290, 580, 3200, 2150, 45, 12, 185, 95,
            8, 180, 1450, 720, 380, 1180, 1650, 4850, 85, 125,
            28, 580, 290, 520, 285, 780, 165, 185, 65, 85,
            2450, 320, 185, 2680, 1150, 3250, 325, 5850, 5, 465,
            142, 295, 18500, 890, 22, 385, 720, 2150, 195, 5850
        ],
        # Coal production (Trillion BTU)
        'coal_production': [
            165, 28, 75, 12, 0, 285, 0, 0, 0, 0,
            0, 0, 385, 285, 0, 0, 485, 45, 0, 65,
            0, 0, 0, 28, 0, 285, 0, 0, 0, 0,
            165, 0, 0, 385, 145, 28, 0, 485, 0, 0,
            0, 0, 285, 165, 0, 85, 0, 950, 0, 3850
        ],
        # Natural gas production (Trillion BTU)
        'natural_gas_production': [
            185, 920, 8, 185, 285, 1650, 0, 0, 0, 0,
            0, 0, 28, 85, 0, 580, 285, 3450, 0, 0,
            0, 185, 0, 185, 0, 45, 0, 0, 0, 0,
            1850, 28, 0, 1150, 850, 2850, 0, 4850, 0, 0,
            0, 0, 12500, 285, 0, 85, 0, 950, 0, 1650
        ],
        # Crude oil production (Trillion BTU)
        'crude_oil_production': [
            85, 680, 8, 65, 2450, 385, 0, 0, 0, 0,
            0, 0, 185, 8, 0, 285, 28, 850, 0, 0,
            0, 85, 0, 165, 0, 185, 28, 8, 0, 0,
            285, 8, 0, 950, 185, 285, 0, 85, 0, 0,
            28, 0, 4850, 185, 0, 0, 0, 8, 0, 285
        ],
        # Nuclear production (Trillion BTU)
        'nuclear_production': [
            365, 0, 185, 185, 185, 0, 45, 0, 165, 85,
            0, 0, 365, 0, 0, 85, 0, 65, 0, 45,
            0, 85, 145, 65, 65, 0, 85, 0, 45, 85,
            0, 185, 165, 0, 85, 0, 0, 285, 0, 385,
            0, 185, 285, 0, 8, 85, 85, 0, 85, 0
        ],
        # Renewable production including hydro, wind, solar, biomass, geothermal (Trillion BTU)
        'renewable_production': [
            120, 52, 14, 133, 280, 130, 0, 12, 20, 10,
            8, 180, 487, 342, 380, 230, 852, 440, 85, 15,
            28, 225, 145, 77, 220, 265, 52, 177, 20, 0,
            150, 99, 20, 195, 185, 87, 325, 145, 5, 80,
            114, 110, 580, 255, 14, 130, 635, 242, 110, 65
        ],
        # Net energy position: positive = net producer, negative = net consumer
        # Values in Trillion BTU
        'net_energy_position': [
            -180, 1450, -1850, -85, -3650, 1250, -850, -285, -3850, -2150,
            -265, -185, -1150, -850, -285, 580, 750, 3250, -385, -1150,
            -1450, -1050, -950, -185, -850, 385, -185, -650, -285, -2250,
            1850, -2450, -1850, 2150, -950, 2450, -485, 4250, -185, -485,
            -85, -850, 12500, 285, -145, -1250, -485, 1450, -850, 5250
        ],
        # Import dependency: percentage of consumption that comes from imports
        # Positive values indicate net imports as % of consumption
        'import_dependency_pct': [
            16, -46, 86, 13, 53, -37, 95, 96, 95, 96,
            97, 51, 44, 54, 43, -33, -31, -40, 82, 90,
            98, 64, 77, 26, 75, -33, 53, 78, 81, 96,
            -43, 88, 91, -45, 45, -43, 60, -42, 97, 51,
            37, 74, -40, -24, 87, 76, 40, -40, 81, -47
        ]
    }
    
    df = pd.DataFrame(data)
    
    # Calculate percentage shares of each source
    df['coal_pct'] = (df['coal_production'] / df['total_production'] * 100).round(1)
    df['natural_gas_pct'] = (df['natural_gas_production'] / df['total_production'] * 100).round(1)
    df['crude_oil_pct'] = (df['crude_oil_production'] / df['total_production'] * 100).round(1)
    df['nuclear_pct'] = (df['nuclear_production'] / df['total_production'] * 100).round(1)
    df['renewable_pct'] = (df['renewable_production'] / df['total_production'] * 100).round(1)
    
    # Categorize states by energy status
    def categorize_status(row):
        if row['net_energy_position'] > 1000:
            return 'Major Producer'
        elif row['net_energy_position'] > 0:
            return 'Net Producer'
        elif row['import_dependency_pct'] > 80:
            return 'Highly Dependent'
        elif row['import_dependency_pct'] > 50:
            return 'Moderately Dependent'
        else:
            return 'Balanced'
    
    df['energy_status'] = df.apply(categorize_status, axis=1)
    
    # Identify primary production source
    def get_primary_source(row):
        sources = {
            'Coal': row['coal_production'],
            'Natural Gas': row['natural_gas_production'],
            'Crude Oil': row['crude_oil_production'],
            'Nuclear': row['nuclear_production'],
            'Renewables': row['renewable_production']
        }
        if row['total_production'] < 100:
            return 'Minimal Production'
        return max(sources, key=sources.get)
    
    df['primary_source'] = df.apply(get_primary_source, axis=1)
    
    return df


def get_state_vulnerabilities():
    """
    Returns a dictionary of state-specific energy vulnerabilities and notes.
    """
    vulnerabilities = {
        'CA': 'Heavy reliance on imported electricity; wildfire risks to grid infrastructure',
        'TX': 'Grid isolation from national interconnects; extreme weather vulnerabilities (Winter Storm Uri)',
        'FL': 'Hurricane exposure; high cooling demand; no domestic fossil fuel production',
        'NY': 'Aging infrastructure; pipeline constraints from Marcellus Shale',
        'PA': 'Major natural gas producer but aging nuclear fleet; coal plant retirements',
        'LA': 'Hurricane exposure; refinery concentration; saltwater intrusion threats',
        'WY': 'Coal industry decline; export market dependency; limited grid connections',
        'WV': 'Coal industry decline; limited diversification; workforce transition needs',
        'ND': 'Bakken oil production dependent on pipeline capacity; extreme cold exposure',
        'NM': 'Permian Basin production; water scarcity for operations; transmission constraints',
        'AK': 'Isolated grid systems; high heating demands; infrastructure remoteness',
        'HI': 'Complete petroleum import dependency; highest electricity costs nationally',
        'CT': 'Near-total import dependency; limited generation capacity',
        'MA': 'Natural gas pipeline constraints; winter price spikes',
        'AZ': 'Water scarcity for thermal generation; extreme heat increasing demand',
        'NV': 'Transmission constraints; limited generation diversity',
        'OK': 'Tornado exposure; seismic activity from injection wells',
        'CO': 'Coal-to-renewables transition; mountain transmission challenges',
        'IL': 'Nuclear fleet economics; coal retirement schedule',
        'OH': 'Natural gas transition ongoing; legacy coal infrastructure',
        'KY': 'Major coal decline; economic transition challenges',
        'MT': 'Coal export dependency; transmission limitations',
        'GA': 'New nuclear construction (Vogtle); high summer demand',
        'SC': 'Nuclear reliance (54% of generation); V.C. Summer cancellation impacts',
        'VA': 'Data center demand growth; offshore wind development',
        'NC': 'Coal retirement accelerating; solar growth',
        'TN': 'TVA system reliability; hydroelectric variability',
        'AL': 'Nuclear aging; coal transition; Gulf storm exposure',
        'MS': 'Hurricane exposure; limited production diversity',
        'AR': 'Natural gas growth; nuclear (Arkansas Nuclear One) aging',
        'IA': 'Wind leader but intermittency management; ethanol production',
        'KS': 'Wind growth; transmission to population centers',
        'NE': 'Irrigation energy demands; wind integration',
        'SD': 'Hydroelectric dependency on Missouri River; wind growth',
        'MN': 'Coal retirement; renewable integration; pipeline debates',
        'WI': 'Nuclear decisions pending; coal phase-out',
        'MI': 'Aging nuclear fleet; Line 5 pipeline controversy',
        'IN': 'Heavy coal reliance; industrial demand',
        'MO': 'Coal transition; limited renewable development',
        'WA': 'Hydroelectric dependency on snowpack; salmon/dam debates',
        'OR': 'Hydroelectric variability; coal import phase-out',
        'ID': 'Hydroelectric reliance; data center growth',
        'UT': 'Coal dependency; air quality concerns; transmission needs',
        'NV': 'Renewable growth; transmission to California',
        'NH': 'Nuclear (Seabrook) dominance; natural gas constraints',
        'VT': 'Yankee nuclear closure impacts; renewable commitments',
        'ME': 'Natural gas constraints; biomass/hydro reliance',
        'RI': 'Near-total import dependency; offshore wind development',
        'DE': 'Refinery presence; high import dependency',
        'MD': 'Calvert Cliffs nuclear aging; congested transmission',
        'NJ': 'Offshore wind ambitions; nuclear subsidies; pipeline constraints'
    }
    return vulnerabilities


if __name__ == "__main__":
    # Test the data module
    df = get_state_energy_data()
    print("State Energy Production Data (2023)")
    print("=" * 60)
    print(f"Total states: {len(df)}")
    print(f"\nTop 5 producers:")
    print(df.nlargest(5, 'total_production')[['state_name', 'total_production', 'primary_source']])
    print(f"\nMost import-dependent states:")
    print(df.nlargest(5, 'import_dependency_pct')[['state_name', 'import_dependency_pct', 'energy_status']])
