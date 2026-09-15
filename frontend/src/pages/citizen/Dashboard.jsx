import React, { useState, useEffect } from 'react';
import Card, { StatCard } from '../../components/Card';
import Map from '../../components/Map';
import { api } from '../../services/api';

const CitizenDashboard = () => {
  const [stats, setStats] = useState(null);
  const [loading, setLoading] = useState(true);
  const [mapLocations, setMapLocations] = useState([]);

  useEffect(() => {
    const fetchStats = async () => {
      try {
        const response = await api.get('/dashboard/citizen');
        setStats(response.data);
        
        // Fetch locations for map
        const gisResponse = await api.get('/gis/locations');
        if (gisResponse.data && gisResponse.data.features) {
            const parsedLocations = gisResponse.data.features.map(f => ({
                id: f.properties.id,
                lat: f.geometry.coordinates[1],
                lng: f.geometry.coordinates[0],
                popup: `${f.properties.name}: ${f.properties.type}`
            }));
            setMapLocations(parsedLocations);
        } else {
             setMapLocations([
                { id: 1, lat: 20.0063, lng: 73.7910, popup: "City Center: Moderate Traffic" },
                { id: 2, lat: 20.0100, lng: 73.7950, popup: "College Road: High Traffic" },
            ]);
        }
      } catch (error) {
        console.error('Failed to fetch dashboard stats:', error);
      } finally {
        setLoading(false);
      }
    };

    fetchStats();
  }, []);

  return (
    <div style={{ padding: '1rem' }}>
      <header style={{ marginBottom: '2rem' }}>
        <h1 style={{ margin: 0, color: 'var(--primary-color)' }}>Public Portal</h1>
        <p style={{ color: '#666', marginTop: '0.5rem' }}>Live updates for Nashik City.</p>
      </header>

      <div style={{ 
        display: 'grid', 
        gridTemplateColumns: 'repeat(auto-fit, minmax(240px, 1fr))', 
        gap: '1.5rem',
        marginBottom: '2rem'
      }}>
        <StatCard title="Current City Traffic" value="MODERATE" trend="down" />
        <StatCard title="Weather" value="28°C" subtitle="Clear, 5% Rain chance" />
        <StatCard title="Active Public Events" value="2" />
      </div>

      <div style={{ 
        display: 'grid', 
        gridTemplateColumns: '2fr 1fr', 
        gap: '1.5rem',
        height: '500px'
      }}>
        <Card title="Live City Map" style={{ height: '100%' }}>
           <Map markers={mapLocations} height="100%" />
        </Card>
        
        <Card title="Important Updates">
            <div style={{ display: 'flex', flexDirection: 'column', gap: '1rem' }}>
                <div style={{ padding: '1rem', background: '#e2e8f0', borderRadius: '4px' }}>
                    <strong>Upcoming Event:</strong> Kumbh Mela Preparations starting next week. Expect diversions at Goda Ghat.
                </div>
                <div style={{ padding: '1rem', background: '#feebc8', borderRadius: '4px', borderLeft: '4px solid #dd6b20' }}>
                    <strong>Traffic Alert:</strong> Heavy congestion on Gangapur Road due to roadworks. Use alternative routes.
                </div>
            </div>
        </Card>
      </div>
    </div>
  );
};

export default CitizenDashboard;
