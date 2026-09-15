import React, { useState, useEffect } from 'react';
import Card, { StatCard } from '../../components/Card';
import Map from '../../components/Map';
import { api } from '../../services/api';

const CrowdMonitoring = () => {
  const [locations, setLocations] = useState([]);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    const fetchLocations = async () => {
      try {
        // Fetch locations and maybe recent crowd data
        const response = await api.get('/locations?type=religious'); // Example for Nashik
        
        const mappedLocations = response.data.locations.map(loc => ({
            id: loc.id,
            lat: loc.latitude || 20.0063 + (Math.random() - 0.5) * 0.05,
            lng: loc.longitude || 73.7910 + (Math.random() - 0.5) * 0.05,
            popup: (
                <div>
                    <strong>{loc.name}</strong><br/>
                    Crowd Level: <span style={{ color: 'green' }}>Normal</span>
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
        <h1 style={{ margin: 0, color: 'var(--primary-color)' }}>Crowd Monitoring (IPSME)</h1>
        <p style={{ color: '#666', marginTop: '0.5rem' }}>Live analysis of public spaces and event venues.</p>
      </header>
      
      <div style={{ 
        display: 'grid', 
        gridTemplateColumns: 'repeat(auto-fit, minmax(240px, 1fr))', 
        gap: '1.5rem',
        marginBottom: '2rem'
      }}>
        <StatCard title="Total Monitored Areas" value={locations.length || 0} />
        <StatCard title="Overall Risk Level" value="LOW" trend="down" />
      </div>

      <div style={{ 
        display: 'grid', 
        gridTemplateColumns: '2fr 1fr', 
        gap: '1.5rem',
        height: '500px'
      }}>
        <Card title="City Crowd Map" style={{ height: '100%' }}>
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
                [ Live Crowd Video Feed ]
            </div>
            
            <div style={{ padding: '1rem', backgroundColor: '#f7fafc', borderRadius: '4px' }}>
                <h4 style={{ margin: '0 0 0.5rem 0' }}>Current Detections</h4>
                <ul style={{ margin: 0, paddingLeft: '1.2rem' }}>
                    <li>Estimated Persons: ~120</li>
                    <li>Density: 0.8 / sq m</li>
                    <li>Risk Estimate: Low</li>
                </ul>
            </div>
        </Card>
      </div>
    </div>
  );
};

export default CrowdMonitoring;
