import streamlit as st
import folium
from streamlit_folium import st_folium

# 1. Page Configuration
st.set_page_config(page_title="Hyderabad GIS Dashboard", page_icon="🗺️", layout="wide")
st.title("🗺️ Hyderabad Interactive Spatial Buffer Dashboard")
st.markdown("Adjust the **Buffer Radius** and filter **Landmark Categories** in the sidebar to explore spatial coverage in real time.")

# 2. Sample Hyderabad Spatial Dataset
landmarks = [
    {"name": "Charminar", "lat": 17.3616, "lon": 78.4747, "type": "Historic"},
    {"name": "Golconda Fort", "lat": 17.3833, "lon": 78.4011, "type": "Historic"},
    {"name": "Hussain Sagar", "lat": 17.4239, "lon": 78.4738, "type": "Nature"},
    {"name": "HITEC City", "lat": 17.4435, "lon": 78.3772, "type": "Tech Hub"},
    {"name": "Habsiguda Hub", "lat": 17.4168, "lon": 78.5416, "type": "Tech Hub"},
    {"name": "Uppal Stadium", "lat": 17.4059, "lon": 78.5591, "type": "Nature"}
]

# 3. Sidebar Interactive Controls
st.sidebar.header("⚙️ Spatial Controls")
buffer_km = st.sidebar.slider("Buffer Radius (km)", min_value=0.5, max_value=10.0, value=2.5, step=0.5)
selected_types = st.sidebar.multiselect(
    "Filter by Category",
    options=["Historic", "Nature", "Tech Hub"],
    default=["Historic", "Nature", "Tech Hub"]
)

# 4. Filter Data Based on User Selection
filtered_places = [p for p in landmarks if p["type"] in selected_types]

# 5. Display Summary Metrics at the Top
col1, col2, col3 = st.columns(3)
col1.metric("Active Locations", len(filtered_places))
col2.metric("Buffer Radius", f"{buffer_km} km")
col3.metric("Approx. Zone Area (each)", f"{3.1416 * (buffer_km ** 2):.1f} sq km")

# 6. Build the Folium Map using Esri's Free No-Key Tiles
m = folium.Map(location=[17.40, 78.47], zoom_start=11, tiles="Esri.WorldStreetMap")

color_map = {"Historic": "orange", "Nature": "green", "Tech Hub": "blue"}

for place in filtered_places:
    zone_color = color_map[place["type"]]
    folium.Circle(
        location=[place["lat"], place["lon"]],
        radius=buffer_km * 1000,  # Convert km to meters
        color=zone_color,
        fill=True,
        fill_opacity=0.25,
        tooltip=f"{place['name']} ({buffer_km} km Buffer)"
    ).add_to(m)

    folium.Marker(
        location=[place["lat"], place["lon"]],
        popup=f"<b>{place['name']}</b><br>Category: {place['type']}",
        icon=folium.Icon(color=zone_color)
    ).add_to(m)

# 7. Render Map in Streamlit
st_folium(m, width=1100, height=550)
