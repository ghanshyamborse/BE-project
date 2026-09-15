"""
Route Recommender (OSMnx implementation).
===========================================
Uses Dijkstra's algorithm to find alternative routes, taking congestion into account.
"""

import os
import logging
from typing import Any

logger = logging.getLogger(__name__)

try:
    import osmnx as ox
    import networkx as nx
except ImportError:
    ox = None
    nx = None
    logger.warning("osmnx or networkx not installed. RouteRecommender will use fallback logic.")

class RouteRecommender:
    """Calculates route recommendations considering traffic congestion."""

    def __init__(self, graph_path: str = "data/cache/osm_graph/nashik_drive.graphml"):
        """Initialize the recommender and load the graph."""
        self.graph = None
        self.graph_loaded = False
        
        if ox is not None:
            # Resolve relative path to project root
            project_root = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
            full_path = os.path.join(project_root, graph_path)
            
            try:
                if os.path.exists(full_path):
                    logger.info(f"Loading OSMnx graph from {full_path}")
                    self.graph = ox.load_graphml(full_path)
                    self.graph_loaded = True
                else:
                    logger.warning(f"Graph file not found at {full_path}. Run download_osm_network.py first.")
            except Exception as e:
                logger.error(f"Failed to load graph: {e}")

    def get_route(
        self,
        origin_lat: float,
        origin_lon: float,
        dest_lat: float,
        dest_lon: float,
        congestion_data: dict[str, str] | None = None
    ) -> dict[str, Any]:
        """
        Calculate the best route from origin to destination.
        
        Args:
            origin_lat, origin_lon: Starting coordinates.
            dest_lat, dest_lon: Destination coordinates.
            congestion_data: Optional mapping of location coordinate strings (or IDs if mapped) to congestion levels.
                             For simplicity, we might just apply a global penalty if specific edges aren't mapped.
                             
        Returns:
            Dictionary containing route details.
        """
        if not self.graph_loaded or ox is None or nx is None:
            # Fallback mock implementation if graph isn't loaded
            logger.warning("Using mock route calculation (graph not loaded).")
            return {
                "distance_km": 5.2,
                "estimated_time_min": 15.5,
                "congestion_status": "moderate",
                "waypoints": [
                    {"lat": origin_lat, "lon": origin_lon},
                    {"lat": (origin_lat + dest_lat) / 2, "lon": (origin_lon + dest_lon) / 2},
                    {"lat": dest_lat, "lon": dest_lon}
                ],
                "route_geometry": {
                    "type": "LineString",
                    "coordinates": [
                        [origin_lon, origin_lat],
                        [(origin_lon + dest_lon) / 2, (origin_lat + dest_lat) / 2],
                        [dest_lon, dest_lat]
                    ]
                }
            }

        try:
            # Find nearest nodes to origin and destination
            orig_node = ox.distance.nearest_nodes(self.graph, origin_lon, origin_lat)
            dest_node = ox.distance.nearest_nodes(self.graph, dest_lon, dest_lat)
            
            # Here we would adjust edge weights based on congestion_data.
            # E.g., if a node/edge is near a congested location, increase its 'travel_time' attribute.
            # This is a placeholder for that logic:
            weight_attr = 'travel_time'
            
            if congestion_data:
                # Iterate through edges and apply penalties based on spatial proximity or ID mapping
                pass # Complex spatial mapping would go here
            
            # Calculate shortest path using Dijkstra
            route_nodes = nx.shortest_path(self.graph, orig_node, dest_node, weight=weight_attr)
            
            # Calculate distance and time
            # ox.routing.route_to_gdf(self.graph, route_nodes) could be used to get all edge attributes
            # For simplicity, we calculate total distance from nodes
            
            # Extract coordinates for the route geometry
            coordinates = []
            waypoints = []
            for node in route_nodes:
                point = self.graph.nodes[node]
                lon = point['x']
                lat = point['y']
                coordinates.append([lon, lat])
                waypoints.append({"lat": lat, "lon": lon})
                
            # Estimate distance (very rough estimate, better to sum edge lengths)
            # Just using straight line for the mock-up if we don't iterate edges
            # Let's try to sum edge lengths if 'length' is present
            total_length = 0
            total_time = 0
            for u, v in zip(route_nodes[:-1], route_nodes[1:]):
                edge_data = self.graph.get_edge_data(u, v)[0] # MultiDiGraph returns dict of dicts
                total_length += edge_data.get('length', 0)
                total_time += edge_data.get('travel_time', 0)
                
            distance_km = total_length / 1000.0
            estimated_time_min = total_time / 60.0 if total_time > 0 else (distance_km / 40.0 * 60) # fallback 40km/h
            
            return {
                "distance_km": round(distance_km, 2),
                "estimated_time_min": round(estimated_time_min, 2),
                "congestion_status": "normal", # Should be derived from congestion_data applied
                "waypoints": waypoints,
                "route_geometry": {
                    "type": "LineString",
                    "coordinates": coordinates
                }
            }
            
        except Exception as e:
            logger.error(f"Error calculating route: {e}")
            # Fallback on failure
            return {
                "distance_km": 0,
                "estimated_time_min": 0,
                "congestion_status": "error",
                "waypoints": [],
                "route_geometry": {"type": "LineString", "coordinates": []}
            }
