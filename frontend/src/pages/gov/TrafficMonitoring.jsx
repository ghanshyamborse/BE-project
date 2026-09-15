import React, { useState, useEffect } from 'react';
import Card from '../../components/Card';
import Map from '../../components/Map';
import { api } from '../../services/api';

const TrafficMonitoring = () => {
  const [locations, setLocations] = useState([]);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    const fetchLocations = async () => {
      try {
        const response = await api.get('/locations?type=traffic_junction');
        // Transform for map
        const mappedLocations = response.data.locations.map(loc => ({
            id: loc.id,
            lat: loc.latitude || 20.0063 + (Math.random() - 0.5) * 0.05, // Mock if null
            lng: loc.longitude || 73.7910 + (Math.random() - 0.5) * 0.05,
            popup: (
                <div>
                    <strong>{loc.name}</strong><br/>
                    Status: <span style={{ color: 'orange' }}>Moderate</span>
                </div>
            )
        }));
        setLocations(mappedLocations);
      } catch (error) {
        console.error('Failed to fetch locations:', error);
      } finally {
        setLoading(false);
      }
    };

    fetchLocations();
  }, []);

  return (
    <div style={{ padding: '1rem' }}>
      <header style={{ marginBottom: '2rem' }}>
        <h1 style={{ margin: 0, color: 'var(--primary-color)' }}>Traffic Monitoring (ITME)</h1>
        <p style={{ color: '#666', marginTop: '0.5rem' }}>Live analysis of city traffic junctions.</p>
      </header>

      <div style={{ 
        display: 'grid', 
        gridTemplateColumns: '2fr 1fr', 
        gap: '1.5rem',
        height: '600px'
      }}>
        <Card title="City Traffic Map" style={{ height: '100%' }}>
           {loading ? <p>Loading map...</p> : <Map markers={locations} height="100%" />}
        </Card>
        
        <Card title="Live Feed Analysis">
            <div style={{ 
                height: '200px', 
                backgroundColor: '#333', 
                borderRadius: '4px',
                display: 'flex',
                alignItems: 'center',
                justifyContent: 'center',
                color: 'white',
                marginBottom: '1rem'
            }}>
                [ Live Video Feed Placeholder ]
            </div>
            
            <div style={{ padding: '1rem', backgroundColor: '#f7fafc', borderRadius: '4px' }}>
                <h4 style={{ margin: '0 0 0.5rem 0' }}>Current Detections</h4>
                <ul style={{ margin: 0, paddingLeft: '1.2rem' }}>
                    <li>Cars: 42</li>
                    <li>Motorcycles: 18</li>
                    <li>Buses: 2</li>
                    <li>Trucks: 1</li>
                </ul>
                <div style={{ marginTop: '1rem', fontWeight: 'bold' }}>
                    Congestion Level: <span style={{ color: '#d69e2e' }}>MODERATE</span>
                </div>
            </div>
        </Card>
      </div>
    </div>
  );
};

export default TrafficMonitoring;
