"""
Download OSM Road Network.
==========================
Downloads and saves the road network graph for Nashik using OSMnx.
This ensures routing can happen quickly without fetching data repeatedly.
"""

import logging
from pathlib import Path
import sys
import os

# Ensure we can import osmnx (it might not be installed, but we'll try)
try:
    import osmnx as ox
except ImportError:
    print("osmnx is not installed. Please install it using `pip install osmnx`")
    sys.exit(1)

logger = logging.getLogger(__name__)

def download_nashik_network(output_path: str = "data/cache/osm_graph/nashik_drive.graphml"):
    """
    Downloads the drive network for Nashik and saves it to a file.
    """
    # Use absolute path based on the script location
    script_dir = os.path.dirname(os.path.abspath(__file__))
    project_root = os.path.dirname(script_dir)
    full_output_path = os.path.join(project_root, output_path)
    
    path = Path(full_output_path)
    path.parent.mkdir(parents=True, exist_ok=True)
    
    city_query = "Nashik, Maharashtra, India"
    logger.info(f"Downloading drive network for {city_query}...")
    
    try:
        # Download the graph
        G = ox.graph_from_place(city_query, network_type="drive")
        
        # Calculate edge speeds and travel times
        G = ox.add_edge_speeds(G)
        G = ox.add_edge_travel_times(G)
        
        # Save to graphml
        ox.save_graphml(G, filepath=full_output_path)
        logger.info(f"Graph saved to {full_output_path}")
        
    except Exception as e:
        logger.error(f"Failed to download network: {e}")

if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO)
    download_nashik_network()
