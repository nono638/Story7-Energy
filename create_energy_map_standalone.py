"""
Interactive Choropleth Map: U.S. State Energy Production

This script creates an interactive Leaflet map with EMBEDDED GeoJSON data
to avoid external fetch issues.

Requirements:
    pip install folium pandas branca

Usage:
    python create_energy_map_standalone.py

Output:
    - energy_choropleth_map.html (interactive map with all data embedded)
"""

import folium
from folium import plugins
import pandas as pd
import json
import branca.colormap as cm
from state_energy_data import get_state_energy_data, get_state_vulnerabilities


def get_us_states_geojson_embedded():
    """
    Returns a minimal GeoJSON structure for US states with simplified coordinates.
    This embedded version ensures the map works without external dependencies.
    """
    # Simplified US States GeoJSON with state abbreviations as IDs
    # Coordinates are simplified for web mapping (reducing file size)
    states_geojson = {
        "type": "FeatureCollection",
        "features": [
            {"type": "Feature", "id": "AL", "properties": {"name": "Alabama"}, 
             "geometry": {"type": "Polygon", "coordinates": [[[-88.4,35.0],[-85.6,35.0],[-85.0,32.2],[-85.0,31.0],[-87.5,30.4],[-88.4,31.0],[-88.4,35.0]]]}},
            {"type": "Feature", "id": "AK", "properties": {"name": "Alaska"},
             "geometry": {"type": "Polygon", "coordinates": [[[-141.0,70.0],[-156.0,71.3],[-169.0,66.0],[-168.0,54.0],[-141.0,60.0],[-130.0,54.5],[-130.0,60.0],[-141.0,60.0],[-141.0,70.0]]]}},
            {"type": "Feature", "id": "AZ", "properties": {"name": "Arizona"},
             "geometry": {"type": "Polygon", "coordinates": [[[-114.8,37.0],[-109.0,37.0],[-109.0,31.3],[-111.1,31.3],[-114.8,32.5],[-114.8,37.0]]]}},
            {"type": "Feature", "id": "AR", "properties": {"name": "Arkansas"},
             "geometry": {"type": "Polygon", "coordinates": [[[-94.6,36.5],[-89.7,36.0],[-90.0,35.0],[-91.0,33.0],[-94.0,33.0],[-94.6,36.5]]]}},
            {"type": "Feature", "id": "CA", "properties": {"name": "California"},
             "geometry": {"type": "Polygon", "coordinates": [[[-124.4,42.0],[-120.0,42.0],[-120.0,39.0],[-114.6,35.0],[-117.0,32.5],[-120.5,34.5],[-122.5,37.8],[-124.4,40.0],[-124.4,42.0]]]}},
            {"type": "Feature", "id": "CO", "properties": {"name": "Colorado"},
             "geometry": {"type": "Polygon", "coordinates": [[[-109.0,41.0],[-102.0,41.0],[-102.0,37.0],[-109.0,37.0],[-109.0,41.0]]]}},
            {"type": "Feature", "id": "CT", "properties": {"name": "Connecticut"},
             "geometry": {"type": "Polygon", "coordinates": [[[-73.7,42.0],[-71.8,42.0],[-71.8,41.0],[-73.7,41.0],[-73.7,42.0]]]}},
            {"type": "Feature", "id": "DE", "properties": {"name": "Delaware"},
             "geometry": {"type": "Polygon", "coordinates": [[[-75.8,39.8],[-75.0,39.8],[-75.0,38.5],[-75.8,38.5],[-75.8,39.8]]]}},
            {"type": "Feature", "id": "FL", "properties": {"name": "Florida"},
             "geometry": {"type": "Polygon", "coordinates": [[[-87.5,31.0],[-85.0,31.0],[-82.0,30.3],[-80.0,25.0],[-81.0,24.5],[-83.0,29.0],[-87.5,30.4],[-87.5,31.0]]]}},
            {"type": "Feature", "id": "GA", "properties": {"name": "Georgia"},
             "geometry": {"type": "Polygon", "coordinates": [[[-85.6,35.0],[-83.1,35.0],[-81.0,32.0],[-80.8,30.4],[-85.0,31.0],[-85.0,32.2],[-85.6,35.0]]]}},
            {"type": "Feature", "id": "HI", "properties": {"name": "Hawaii"},
             "geometry": {"type": "Polygon", "coordinates": [[[-160.0,22.2],[-155.5,20.0],[-154.8,19.5],[-156.0,19.0],[-160.0,22.2]]]}},
            {"type": "Feature", "id": "ID", "properties": {"name": "Idaho"},
             "geometry": {"type": "Polygon", "coordinates": [[[-117.0,49.0],[-111.0,45.0],[-111.0,42.0],[-117.0,42.0],[-117.0,46.0],[-116.5,49.0],[-117.0,49.0]]]}},
            {"type": "Feature", "id": "IL", "properties": {"name": "Illinois"},
             "geometry": {"type": "Polygon", "coordinates": [[[-91.5,42.5],[-87.5,42.5],[-87.5,39.0],[-89.0,37.0],[-91.0,37.0],[-91.5,42.5]]]}},
            {"type": "Feature", "id": "IN", "properties": {"name": "Indiana"},
             "geometry": {"type": "Polygon", "coordinates": [[[-88.1,41.8],[-84.8,41.8],[-84.8,39.0],[-88.1,37.8],[-88.1,41.8]]]}},
            {"type": "Feature", "id": "IA", "properties": {"name": "Iowa"},
             "geometry": {"type": "Polygon", "coordinates": [[[-96.5,43.5],[-91.2,43.5],[-90.1,42.0],[-91.0,40.5],[-96.5,40.5],[-96.5,43.5]]]}},
            {"type": "Feature", "id": "KS", "properties": {"name": "Kansas"},
             "geometry": {"type": "Polygon", "coordinates": [[[-102.0,40.0],[-94.6,40.0],[-94.6,37.0],[-102.0,37.0],[-102.0,40.0]]]}},
            {"type": "Feature", "id": "KY", "properties": {"name": "Kentucky"},
             "geometry": {"type": "Polygon", "coordinates": [[[-89.5,39.0],[-82.0,39.0],[-82.5,37.0],[-83.5,36.5],[-89.0,36.5],[-89.5,39.0]]]}},
            {"type": "Feature", "id": "LA", "properties": {"name": "Louisiana"},
             "geometry": {"type": "Polygon", "coordinates": [[[-94.0,33.0],[-89.0,33.0],[-89.0,29.0],[-92.0,29.0],[-94.0,30.0],[-94.0,33.0]]]}},
            {"type": "Feature", "id": "ME", "properties": {"name": "Maine"},
             "geometry": {"type": "Polygon", "coordinates": [[[-71.0,47.5],[-66.9,45.0],[-67.0,43.0],[-71.0,43.0],[-71.0,45.5],[-71.0,47.5]]]}},
            {"type": "Feature", "id": "MD", "properties": {"name": "Maryland"},
             "geometry": {"type": "Polygon", "coordinates": [[[-79.5,39.7],[-75.0,39.7],[-75.0,38.0],[-76.0,38.0],[-79.5,39.3],[-79.5,39.7]]]}},
            {"type": "Feature", "id": "MA", "properties": {"name": "Massachusetts"},
             "geometry": {"type": "Polygon", "coordinates": [[[-73.5,42.7],[-70.0,42.7],[-70.0,41.5],[-71.0,41.2],[-73.5,42.0],[-73.5,42.7]]]}},
            {"type": "Feature", "id": "MI", "properties": {"name": "Michigan"},
             "geometry": {"type": "Polygon", "coordinates": [[[-90.4,48.0],[-83.0,46.0],[-82.5,42.0],[-84.5,41.7],[-87.0,42.5],[-88.0,45.0],[-90.4,48.0]]]}},
            {"type": "Feature", "id": "MN", "properties": {"name": "Minnesota"},
             "geometry": {"type": "Polygon", "coordinates": [[[-97.2,49.0],[-89.5,49.0],[-89.5,43.5],[-96.5,43.5],[-97.2,49.0]]]}},
            {"type": "Feature", "id": "MS", "properties": {"name": "Mississippi"},
             "geometry": {"type": "Polygon", "coordinates": [[[-91.5,35.0],[-88.2,35.0],[-88.1,30.2],[-89.3,30.2],[-91.5,31.0],[-91.5,35.0]]]}},
            {"type": "Feature", "id": "MO", "properties": {"name": "Missouri"},
             "geometry": {"type": "Polygon", "coordinates": [[[-95.8,40.6],[-89.1,40.0],[-89.2,36.5],[-90.2,36.0],[-94.6,36.5],[-95.8,40.6]]]}},
            {"type": "Feature", "id": "MT", "properties": {"name": "Montana"},
             "geometry": {"type": "Polygon", "coordinates": [[[-116.0,49.0],[-104.0,49.0],[-104.0,45.0],[-111.0,45.0],[-116.0,46.0],[-116.0,49.0]]]}},
            {"type": "Feature", "id": "NE", "properties": {"name": "Nebraska"},
             "geometry": {"type": "Polygon", "coordinates": [[[-104.0,43.0],[-96.5,43.0],[-95.3,40.0],[-102.0,40.0],[-104.0,43.0]]]}},
            {"type": "Feature", "id": "NV", "properties": {"name": "Nevada"},
             "geometry": {"type": "Polygon", "coordinates": [[[-120.0,42.0],[-114.0,42.0],[-114.0,36.0],[-120.0,39.0],[-120.0,42.0]]]}},
            {"type": "Feature", "id": "NH", "properties": {"name": "New Hampshire"},
             "geometry": {"type": "Polygon", "coordinates": [[[-72.5,45.3],[-70.7,43.5],[-70.8,42.7],[-72.5,42.7],[-72.5,45.3]]]}},
            {"type": "Feature", "id": "NJ", "properties": {"name": "New Jersey"},
             "geometry": {"type": "Polygon", "coordinates": [[[-75.5,41.4],[-74.0,41.4],[-73.9,38.9],[-75.5,39.4],[-75.5,41.4]]]}},
            {"type": "Feature", "id": "NM", "properties": {"name": "New Mexico"},
             "geometry": {"type": "Polygon", "coordinates": [[[-109.0,37.0],[-103.0,37.0],[-103.0,32.0],[-106.5,31.8],[-109.0,31.3],[-109.0,37.0]]]}},
            {"type": "Feature", "id": "NY", "properties": {"name": "New York"},
             "geometry": {"type": "Polygon", "coordinates": [[[-79.8,43.0],[-73.3,45.0],[-71.9,41.3],[-74.3,40.5],[-79.8,42.0],[-79.8,43.0]]]}},
            {"type": "Feature", "id": "NC", "properties": {"name": "North Carolina"},
             "geometry": {"type": "Polygon", "coordinates": [[[-84.3,36.6],[-75.5,36.6],[-75.5,34.0],[-78.5,33.9],[-84.3,35.0],[-84.3,36.6]]]}},
            {"type": "Feature", "id": "ND", "properties": {"name": "North Dakota"},
             "geometry": {"type": "Polygon", "coordinates": [[[-104.0,49.0],[-96.6,49.0],[-96.6,45.9],[-104.0,46.0],[-104.0,49.0]]]}},
            {"type": "Feature", "id": "OH", "properties": {"name": "Ohio"},
             "geometry": {"type": "Polygon", "coordinates": [[[-84.8,42.0],[-80.5,42.0],[-80.5,38.4],[-84.8,38.8],[-84.8,42.0]]]}},
            {"type": "Feature", "id": "OK", "properties": {"name": "Oklahoma"},
             "geometry": {"type": "Polygon", "coordinates": [[[-103.0,37.0],[-94.4,37.0],[-94.4,33.6],[-100.0,34.6],[-100.0,36.5],[-103.0,37.0]]]}},
            {"type": "Feature", "id": "OR", "properties": {"name": "Oregon"},
             "geometry": {"type": "Polygon", "coordinates": [[[-124.6,46.3],[-117.0,46.0],[-117.0,42.0],[-124.6,42.0],[-124.6,46.3]]]}},
            {"type": "Feature", "id": "PA", "properties": {"name": "Pennsylvania"},
             "geometry": {"type": "Polygon", "coordinates": [[[-80.5,42.3],[-74.7,42.0],[-75.0,39.7],[-80.5,39.7],[-80.5,42.3]]]}},
            {"type": "Feature", "id": "RI", "properties": {"name": "Rhode Island"},
             "geometry": {"type": "Polygon", "coordinates": [[[-71.9,42.0],[-71.1,42.0],[-71.1,41.1],[-71.9,41.1],[-71.9,42.0]]]}},
            {"type": "Feature", "id": "SC", "properties": {"name": "South Carolina"},
             "geometry": {"type": "Polygon", "coordinates": [[[-83.4,35.2],[-79.0,34.5],[-78.5,33.9],[-80.8,32.0],[-83.3,34.0],[-83.4,35.2]]]}},
            {"type": "Feature", "id": "SD", "properties": {"name": "South Dakota"},
             "geometry": {"type": "Polygon", "coordinates": [[[-104.0,46.0],[-96.4,46.0],[-96.4,42.5],[-104.0,43.0],[-104.0,46.0]]]}},
            {"type": "Feature", "id": "TN", "properties": {"name": "Tennessee"},
             "geometry": {"type": "Polygon", "coordinates": [[[-90.3,36.5],[-81.6,36.6],[-82.0,35.0],[-90.3,35.0],[-90.3,36.5]]]}},
            {"type": "Feature", "id": "TX", "properties": {"name": "Texas"},
             "geometry": {"type": "Polygon", "coordinates": [[[-106.6,36.5],[-100.0,36.5],[-100.0,34.6],[-94.0,33.6],[-93.5,30.0],[-97.0,26.0],[-103.0,29.0],[-106.5,32.0],[-106.6,36.5]]]}},
            {"type": "Feature", "id": "UT", "properties": {"name": "Utah"},
             "geometry": {"type": "Polygon", "coordinates": [[[-114.0,42.0],[-109.0,41.0],[-109.0,37.0],[-114.0,37.0],[-114.0,42.0]]]}},
            {"type": "Feature", "id": "VT", "properties": {"name": "Vermont"},
             "geometry": {"type": "Polygon", "coordinates": [[[-73.4,45.0],[-71.5,45.0],[-71.5,42.7],[-73.3,42.7],[-73.4,45.0]]]}},
            {"type": "Feature", "id": "VA", "properties": {"name": "Virginia"},
             "geometry": {"type": "Polygon", "coordinates": [[[-83.7,39.5],[-75.2,38.0],[-75.9,36.5],[-83.7,36.6],[-83.7,39.5]]]}},
            {"type": "Feature", "id": "WA", "properties": {"name": "Washington"},
             "geometry": {"type": "Polygon", "coordinates": [[[-124.8,49.0],[-117.0,49.0],[-117.0,46.0],[-124.8,46.3],[-124.8,49.0]]]}},
            {"type": "Feature", "id": "WV", "properties": {"name": "West Virginia"},
             "geometry": {"type": "Polygon", "coordinates": [[[-82.6,39.5],[-77.7,39.3],[-78.0,37.5],[-81.0,37.2],[-82.6,38.4],[-82.6,39.5]]]}},
            {"type": "Feature", "id": "WI", "properties": {"name": "Wisconsin"},
             "geometry": {"type": "Polygon", "coordinates": [[[-92.9,47.0],[-86.8,46.0],[-87.0,42.5],[-92.9,42.5],[-92.9,47.0]]]}},
            {"type": "Feature", "id": "WY", "properties": {"name": "Wyoming"},
             "geometry": {"type": "Polygon", "coordinates": [[[-111.0,45.0],[-104.0,45.0],[-104.0,41.0],[-111.0,41.0],[-111.0,45.0]]]}}
        ]
    }
    return states_geojson


def get_state_centroids():
    """Returns approximate centroid coordinates for each US state."""
    return {
        'AL': (32.806671, -86.791130), 'AK': (61.370716, -152.404419),
        'AZ': (33.729759, -111.431221), 'AR': (34.969704, -92.373123),
        'CA': (36.116203, -119.681564), 'CO': (39.059811, -105.311104),
        'CT': (41.597782, -72.755371), 'DE': (39.318523, -75.507141),
        'FL': (27.766279, -81.686783), 'GA': (33.040619, -83.643074),
        'HI': (21.094318, -157.498337), 'ID': (44.240459, -114.478828),
        'IL': (40.349457, -88.986137), 'IN': (39.849426, -86.258278),
        'IA': (42.011539, -93.210526), 'KS': (38.526600, -96.726486),
        'KY': (37.668140, -84.670067), 'LA': (31.169546, -91.867805),
        'ME': (44.693947, -69.381927), 'MD': (39.063946, -76.802101),
        'MA': (42.230171, -71.530106), 'MI': (43.326618, -84.536095),
        'MN': (45.694454, -93.900192), 'MS': (32.741646, -89.678696),
        'MO': (38.456085, -92.288368), 'MT': (46.921925, -110.454353),
        'NE': (41.125370, -98.268082), 'NV': (38.313515, -117.055374),
        'NH': (43.452492, -71.563896), 'NJ': (40.298904, -74.521011),
        'NM': (34.840515, -106.248482), 'NY': (42.165726, -74.948051),
        'NC': (35.630066, -79.806419), 'ND': (47.528912, -99.784012),
        'OH': (40.388783, -82.764915), 'OK': (35.565342, -96.928917),
        'OR': (44.572021, -122.070938), 'PA': (40.590752, -77.209755),
        'RI': (41.680893, -71.511780), 'SC': (33.856892, -80.945007),
        'SD': (44.299782, -99.438828), 'TN': (35.747845, -86.692345),
        'TX': (31.054487, -97.563461), 'UT': (40.150032, -111.862434),
        'VT': (44.045876, -72.710686), 'VA': (37.769337, -78.169968),
        'WA': (47.400902, -121.490494), 'WV': (38.491226, -80.954453),
        'WI': (44.268543, -89.616508), 'WY': (42.755966, -107.302490)
    }


def create_energy_map():
    """Creates an interactive choropleth map of U.S. state energy production."""
    
    # Load data
    df = get_state_energy_data()
    vulnerabilities = get_state_vulnerabilities()
    
    # Add vulnerabilities to dataframe
    df['vulnerability'] = df['state'].map(vulnerabilities).fillna('No specific vulnerabilities identified')
    
    # Create state lookup dictionary
    state_data = df.set_index('state').to_dict('index')
    
    # Get embedded GeoJSON
    states_geojson = get_us_states_geojson_embedded()
    
    # Create base map centered on continental US
    m = folium.Map(
        location=[39.8283, -98.5795],
        zoom_start=4,
        tiles='cartodbpositron',
        control_scale=True
    )
    
    # Create colormap
    colormap = cm.LinearColormap(
        colors=['#fde725', '#5ec962', '#21918c', '#3b528b', '#440154'],
        vmin=0,
        vmax=6000,
        caption='Total Energy Production (Trillion BTU)'
    )
    
    # Style function for choropleth
    def style_function(feature):
        state_abbrev = feature['id']
        if state_abbrev in state_data:
            production = state_data[state_abbrev]['total_production']
            if production > 3500:
                color = '#440154'  # Dark purple - highest
            elif production > 1500:
                color = '#3b528b'  # Blue - high
            elif production > 500:
                color = '#21918c'  # Teal - moderate
            elif production > 200:
                color = '#5ec962'  # Green - low
            else:
                color = '#fde725'  # Yellow - minimal
        else:
            color = '#cccccc'
        return {
            'fillColor': color,
            'fillOpacity': 0.7,
            'color': 'white',
            'weight': 1.5,
        }
    
    def highlight_function(feature):
        return {
            'fillOpacity': 0.9,
            'weight': 3,
            'color': '#333333'
        }
    
    # Add GeoJSON choropleth layer
    folium.GeoJson(
        states_geojson,
        name='State Energy Production',
        style_function=style_function,
        highlight_function=highlight_function,
        tooltip=folium.GeoJsonTooltip(
            fields=['name'],
            aliases=['State:'],
            style='background-color: white; color: #333333; font-family: arial; font-size: 12px; padding: 10px;'
        )
    ).add_to(m)
    
    # Add interactive markers with detailed popups
    state_coords = get_state_centroids()
    
    for _, row in df.iterrows():
        if row['state'] in state_coords:
            lat, lon = state_coords[row['state']]
            d = state_data[row['state']]
            
            # Status styling
            status = d['energy_status']
            if status == 'Major Producer':
                status_color, status_icon = '#2ecc71', '⚡'
            elif status == 'Net Producer':
                status_color, status_icon = '#27ae60', '✓'
            elif status == 'Highly Dependent':
                status_color, status_icon = '#e74c3c', '⚠️'
            elif status == 'Moderately Dependent':
                status_color, status_icon = '#f39c12', '!'
            else:
                status_color, status_icon = '#3498db', '○'
            
            # Mini bar helper
            def bar(pct, color):
                return f'<div style="background:{color};width:{max(pct*2, 0)}px;height:12px;display:inline-block;margin-right:3px;"></div>'
            
            popup_html = f"""
            <div style="font-family: Arial, sans-serif; width: 320px; padding: 10px;">
                <h3 style="margin:0 0 10px 0; color:#2c3e50; border-bottom: 2px solid #3498db; padding-bottom: 5px;">
                    {d['state_name']}
                </h3>
                <div style="background:#f8f9fa; padding:8px; border-radius:5px; margin-bottom:10px;">
                    <b style="color:#2c3e50;">Total Production:</b> 
                    <span style="font-size:1.1em; color:#2980b9;">{d['total_production']:,.0f} TBtu</span>
                </div>
                <div style="margin-bottom:10px;">
                    <b style="color:#2c3e50;">Production by Source:</b>
                    <table style="width:100%; margin-top:5px; font-size:0.9em;">
                        <tr><td style="padding:3px;">Coal</td><td>{bar(d['coal_pct'], '#34495e')}</td><td style="text-align:right;">{d['coal_pct']:.1f}%</td></tr>
                        <tr><td style="padding:3px;">Natural Gas</td><td>{bar(d['natural_gas_pct'], '#3498db')}</td><td style="text-align:right;">{d['natural_gas_pct']:.1f}%</td></tr>
                        <tr><td style="padding:3px;">Crude Oil</td><td>{bar(d['crude_oil_pct'], '#e67e22')}</td><td style="text-align:right;">{d['crude_oil_pct']:.1f}%</td></tr>
                        <tr><td style="padding:3px;">Nuclear</td><td>{bar(d['nuclear_pct'], '#9b59b6')}</td><td style="text-align:right;">{d['nuclear_pct']:.1f}%</td></tr>
                        <tr><td style="padding:3px;">Renewables</td><td>{bar(d['renewable_pct'], '#27ae60')}</td><td style="text-align:right;">{d['renewable_pct']:.1f}%</td></tr>
                    </table>
                </div>
                <div style="background:#f8f9fa; padding:8px; border-radius:5px; margin-bottom:10px;">
                    <b>Primary Source:</b> {d['primary_source']}<br>
                    <b>Status:</b> <span style="color:{status_color}; font-weight:bold;">{status_icon} {d['energy_status']}</span><br>
                    <b>Import Dependency:</b> {d['import_dependency_pct']:.0f}%
                </div>
                <div style="font-size:0.85em; color:#7f8c8d; border-left:3px solid #e74c3c; padding-left:8px;">
                    <b>Vulnerability:</b> {d['vulnerability']}
                </div>
            </div>
            """
            
            folium.CircleMarker(
                location=[lat, lon],
                radius=6,
                popup=folium.Popup(popup_html, max_width=350),
                color='white',
                weight=2,
                fill=True,
                fillColor='#3498db',
                fillOpacity=0.7
            ).add_to(m)
    
    # Add colormap legend
    colormap.add_to(m)
    
    # Add custom legend
    legend_html = '''
    <div style="position: fixed; bottom: 50px; left: 50px; z-index: 1000;
                background-color: white; padding: 15px; border-radius: 8px;
                border: 2px solid #333; font-family: Arial, sans-serif;
                box-shadow: 3px 3px 10px rgba(0,0,0,0.3);">
        <h4 style="margin: 0 0 10px 0; font-size: 14px;">Energy Status</h4>
        <div style="font-size: 12px;">
            <div style="margin: 5px 0;"><span style="color:#2ecc71;">⚡</span> Major Producer (&gt;1000 TBtu net)</div>
            <div style="margin: 5px 0;"><span style="color:#27ae60;">✓</span> Net Producer</div>
            <div style="margin: 5px 0;"><span style="color:#f39c12;">!</span> Moderately Dependent (50-80%)</div>
            <div style="margin: 5px 0;"><span style="color:#e74c3c;">⚠️</span> Highly Dependent (&gt;80%)</div>
            <div style="margin: 5px 0;"><span style="color:#3498db;">○</span> Balanced</div>
        </div>
        <hr style="margin: 10px 0;">
        <p style="font-size: 10px; color: #666; margin: 0;">
            Data Source: EIA SEDS (2023)<br>
            Click markers for details
        </p>
    </div>
    '''
    m.get_root().html.add_child(folium.Element(legend_html))
    
    # Add title
    title_html = '''
    <div style="position: fixed; top: 10px; left: 50%; transform: translateX(-50%); z-index: 1000;
                background-color: rgba(255,255,255,0.95); padding: 15px 30px; border-radius: 8px;
                border: 2px solid #2c3e50; font-family: Arial, sans-serif;
                box-shadow: 3px 3px 10px rgba(0,0,0,0.2);">
        <h2 style="margin: 0; color: #2c3e50; font-size: 18px; text-align: center;">
            U.S. State Energy Production &amp; Dependencies
        </h2>
        <p style="margin: 5px 0 0 0; color: #666; font-size: 12px; text-align: center;">
            Regional Strengths and Vulnerabilities for Energy Security
        </p>
    </div>
    '''
    m.get_root().html.add_child(folium.Element(title_html))
    
    # Add fullscreen and layer control
    plugins.Fullscreen().add_to(m)
    folium.LayerControl().add_to(m)
    
    return m


if __name__ == "__main__":
    print("Creating interactive energy production map...")
    energy_map = create_energy_map()
    output_path = "energy_choropleth_map.html"
    energy_map.save(output_path)
    print(f"Map saved to: {output_path}")
    print("\nOpen the HTML file in a web browser to view the interactive map.")
    print("Click on any state marker to see detailed energy production information.")
