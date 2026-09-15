import React, { useState } from 'react';
import Card from '../../components/Card';
import Map from '../../components/Map';
import { api } from '../../services/api';

const CitizenRoutes = () => {
  const [origin, setOrigin] = useState('');
  const [destination, setDestination] = useState('');
  const [routeData, setRouteData] = useState(null);
  const [loading, setLoading] = useState(false);

  const handleSearch = async (e) => {
      e.preventDefault();
      setLoading(true);
      
      try {
          // For a real implementation, we would use a geocoder (like Google Maps or Nominatim)
          // to convert origin and destination strings to lat/lng. 
          // Here we mock the coordinates for the API call based on Nashik.
          const payload = {
              origin_lat: 20.0063 + (Math.random() * 0.01 - 0.005),
              origin_lon: 73.7910 + (Math.random() * 0.01 - 0.005),
              destination_lat: 20.0063 + (Math.random() * 0.02 - 0.01),
              destination_lon: 73.7910 + (Math.random() * 0.02 - 0.01),
          };

          const response = await api.post('/routes/', payload);
          const data = response.data;

          setRouteData({
              distance: `${data.distance_km} km`,
              time: `${data.estimated_time_min} mins`,
              status: data.congestion_status,
              path: data.waypoints.map((wp, index) => ({
                  id: index,
                  lat: wp.lat,
                  lng: wp.lon,
                  popup: index === 0 ? "Origin" : index === data.waypoints.length - 1 ? "Destination" : "Waypoint"
              }))
          });
      } catch (error) {
          console.error("Failed to calculate route:", error);
          alert("Failed to calculate route.");
      } finally {
          setLoading(false);
      }
  };

  return (
    <div style={{ padding: '1rem' }}>
      <header style={{ marginBottom: '2rem' }}>
        <h1 style={{ margin: 0, color: 'var(--primary-color)' }}>Smart Route Finder</h1>
        <p style={{ color: '#666', marginTop: '0.5rem' }}>Find the best route considering live traffic and events.</p>
      </header>

      <div style={{ 
        display: 'grid', 
        gridTemplateColumns: '1fr 2fr', 
        gap: '1.5rem',
        height: '600px'
      }}>
        <Card title="Plan Your Journey">
            <form onSubmit={handleSearch} style={{ display: 'flex', flexDirection: 'column', gap: '1rem' }}>
                <div>
                    <label style={{ display: 'block', marginBottom: '0.5rem', fontWeight: 500 }}>Origin</label>
                    <input 
                        type="text" 
                        value={origin}
                        onChange={(e) => setOrigin(e.target.value)}
                        placeholder="E.g., College Road"
                        style={{ width: '100%', padding: '0.75rem', borderRadius: '4px', border: '1px solid #ccc' }}
                        required
                    />
                </div>
                <div>
                    <label style={{ display: 'block', marginBottom: '0.5rem', fontWeight: 500 }}>Destination</label>
                    <input 
                        type="text" 
                        value={destination}
                        onChange={(e) => setDestination(e.target.value)}
                        placeholder="E.g., Goda Ghat"
                        style={{ width: '100%', padding: '0.75rem', borderRadius: '4px', border: '1px solid #ccc' }}
                        required
                    />
                </div>
                <button 
                    type="submit" 
                    className="btn btn-primary"
                    disabled={loading}
                    style={{ marginTop: '1rem' }}
                >
                    {loading ? 'Calculating...' : 'Find Best Route'}
                </button>
            </form>

            {routeData && (
                <div style={{ marginTop: '2rem', padding: '1rem', backgroundColor: '#f7fafc', borderRadius: '4px' }}>
                    <h3 style={{ marginTop: 0 }}>Route Details</h3>
                    <p><strong>Distance:</strong> {routeData.distance}</p>
                    <p><strong>Est. Time:</strong> {routeData.time}</p>
                    <p><strong>Live Conditions:</strong> <span style={{ color: '#dd6b20' }}>{routeData.status}</span></p>
                </div>
            )}
        </Card>
        
        <Card title="Route Map" style={{ height: '100%' }}>
           <Map markers={routeData ? routeData.path : []} height="100%" />
        </Card>
      </div>
    </div>
  );
};

export default CitizenRoutes;
