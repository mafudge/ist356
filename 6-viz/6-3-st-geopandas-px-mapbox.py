import random
import geopandas as gpd
import pandas as pd
import streamlit as st
import plotly.express as px
import streamlit_folium as sf
import folium

from typing import Literal

st.title('Streamlit Geopandas Examples')
st.caption('This is a simple example of how to use Streamlit to create visualizations with Geopandas')

# Load the data
stlucia_gdf = gpd.read_file("./6-viz/data/stlucia.geojson")
stlucia_gdf['Amount'] = stlucia_gdf.apply(lambda row: random.randint(50, 275), axis=1)

wards_df = gpd.read_file("https://raw.githubusercontent.com/mafudge/datasets/refs/heads/master/city-of-syracuse/wards.geojson")
wards_df['amount'] = wards_df.apply(lambda row: random.randint(1, 50), axis=1)

classesdf = pd.read_csv("https://raw.githubusercontent.com/mafudge/datasets/master/delimited/class-schedule.csv")
classes_gdf = gpd.GeoDataFrame(classesdf, 
                               geometry=gpd.points_from_xy(classesdf['Lon'], classesdf['Lat']))

stlucia_df = pd.read_csv("https://raw.githubusercontent.com/mafudge/datasets/refs/heads/master/st-lucia/parishes.csv")
stlucia_df['Amount'] = stlucia_df.apply(lambda row: random.randint(50, 500), axis=1)
center = {"lat": stlucia_df["Lat"].mean(), "lon": stlucia_df["Lng"].mean()}

# One tab per visualization
tab_lucia, tab_wards, tab_classes, tab_scatter, tab_density = st.tabs([
    "Saint Lucia Choropleth",
    "Syracuse Wards",
    "Class Schedule",
    "Parishes - Scatter",
    "Parishes - Density",
])

with tab_lucia:
    st.write("## Saint Lucia Choropleth")
    st.write(stlucia_gdf)
    # change the colormap to OrRd
    sf.folium_static(stlucia_gdf.explore( stlucia_gdf['Amount'], colormap='OrRd' ) )

with tab_wards:
    st.write('## City of Syracuse Wards - Choropleth')
    st.write(wards_df)
    minx, miny, maxx, maxy = wards_df.total_bounds
    wards_map = folium.Map(location=((miny + maxy) / 2, (minx + maxx) / 2), zoom_start=12)
    sf.folium_static(wards_df.explore(wards_df['amount'], m=wards_map, colormap='YlGnBu', legend=True))

with tab_classes:
    st.write('## Syracuse Class Schedule - Map')
    st.write(classes_gdf)
    schine = (43.03986, -76.13375)
    m = folium.Map(location=schine, zoom_start=17)
    mout = classes_gdf.explore(popup="Course", lat="Lat", lon="Lon", m=m, marker_type="marker")
    sf.folium_static(mout)

with tab_scatter:
    st.write('## Saint Lucia Parishes - Scatter (Plotly Express)')
    fig = px.scatter_map(stlucia_df, lat="Lat", lon="Lng", zoom=10, color='Parish',
                         hover_name='Parish', size='Amount', map_style="open-street-map",
                         center=center)
    st.plotly_chart(fig)

with tab_density:
    st.write('## Saint Lucia Parishes - Density (Plotly Express)')
    fig = px.density_map(stlucia_df, lat='Lat', lon='Lng', z='Amount', radius=50,
                         center=center, zoom=10, map_style="satellite")
    st.plotly_chart(fig)