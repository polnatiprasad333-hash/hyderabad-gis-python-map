# hyderabad-gis-python-map
🗺️ Geospatial Data Science & Python GIS Portfolio

A collection of hands-on spatial analysis, automated geoprocessing, and interactive web mapping projects built using Python (GeoPandas, Folium, Shapely, and Pandas) in Google Colab.

📂 Portfolio Projects


#	Project Title	Key GIS Concepts & Tools	Notebook File
1
	Hyderabad Landmarks & Buffer Zone Map	Point geocoding, for loops, conditional styling (if/else), 2 km metric buffer zones (Folium)	hyderabad_buffer_map.ipynb
2
	Telangana Boundary & Spatial Join Analysis	Polygon creation, UTM Zone 44N (EPSG:32644) area calculation, point-in-polygon spatial joins (gpd.sjoin)	telangana_spatial_analysis.ipynb
3
	Nearest-Neighbor & Hub Distance Matrix	Origin-destination vector LineString generation, metric distance calculation, spatial sorting (GeoPandas)	hyderabad_distance_analysis.ipynb
4
	Hussain Sagar Polygon Overlay & Conflict Analysis	Buffer polygon generation, spatial intersection (gpd.overlay), impact area percentage calculations	hyderabad_polygon_overlay.ipynb
5
	Automated CSV-to-GeoJSON Pipeline & Heatmap	Data cleaning (dropna), reusable export functions (def), GeoJSON serialization, weighted HeatMap	hyderabad_csv_to_gis_pipeline.ipynb
6
	Hyderabad Multi-Zone Choropleth Map	Multi-polygon GeoDataFrame modeling, statistical attribute visualization, color-graded choropleth mapping	hyderabad_choropleth_map.ipynb

📂 Portfolio ProjectsExport to Sheets

🛠️ Tech Stack & Libraries

• Spatial Analysis: GeoPandas, Shapely
• Data Wrangling: Pandas
• Interactive Web Mapping: Folium, Esri & CartoDB Basemaps
• Coordinate Systems: WGS 84 (EPSG:4326), WGS 84 / UTM Zone 44N (EPSG:32644)
• Environment: Google Colab & GitHub

🚀 How to Run These Notebooks

1. Click on any .ipynb notebook file in this repository to view the code and outputs directly on GitHub.
2. To run or modify the code interactively in your browser with zero installation, click the Open in Colab badge inside the notebook (or upload the .ipynb file to Google Colab).
