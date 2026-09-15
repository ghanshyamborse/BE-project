import React, { useState, useEffect } from 'react';
import Card, { StatCard } from '../../components/Card';
import Chart from '../../components/Chart';
import { api } from '../../services/api';

const GovDashboard = () => {
  const [stats, setStats] = useState(null);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    const fetchStats = async () => {
      try {
        const response = await api.get('/dashboard/government');
        setStats(response.data);
      } catch (error) {
        console.error('Failed to fetch dashboard stats:', error);
      } finally {
        setLoading(false);
      }
    };

    fetchStats();
  }, []);

  if (loading) return <div>Loading dashboard data...</div>;
  if (!stats) return <div>Failed to load data.</div>;

  // Mock data for charts since backend only provides aggregates right now
  const trafficTrendData = [
    { time: '08:00', level: 45 },
    { time: '09:00', level: 85 },
    { time: '10:00', level: 70 },
    { time: '11:00', level: 40 },
    { time: '12:00', level: 35 },
    { time: '13:00', level: 50 },
    { time: '14:00', level: 45 },
  ];

  return (
    <div style={{ padding: '1rem' }}>
      <header style={{ marginBottom: '2rem' }}>
        <h1 style={{ margin: 0, color: 'var(--primary-color)' }}>Government Dashboard</h1>
        <p style={{ color: '#666', marginTop: '0.5rem' }}>System overview and real-time alerts.</p>
      </header>

      <div style={{ 
        display: 'grid', 
        gridTemplateColumns: 'repeat(auto-fit, minmax(240px, 1fr))', 
        gap: '1.5rem',
        marginBottom: '2rem'
      }}>
        <StatCard 
          title="Active Monitoring Locations" 
          value={stats.total_locations} 
          subtitle={`${stats.active_cctv_sources} CCTV feeds active`}
        />
        <StatCard 
          title="Active Public Events" 
          value={stats.active_events} 
          trend="up"
        />
        <StatCard 
          title="Latest Traffic Status" 
          value={(stats.latest_traffic_level || 'N/A').toUpperCase()} 
          subtitle="City-wide average"
        />
        <StatCard 
          title="Unread Alerts" 
          value={stats.unread_alerts} 
          trend={stats.unread_alerts > 0 ? "down" : null}
        />
      </div>

      <div style={{ 
        display: 'grid', 
        gridTemplateColumns: '1fr 1fr', 
        gap: '1.5rem' 
      }}>
        <Card title="Traffic Congestion Trend (Today)">
          <Chart data={trafficTrendData} xKey="time" yKeys={['level']} />
        </Card>
        
        <Card title="System Alerts">
          {stats.unread_alerts > 0 ? (
             <div style={{ display: 'flex', flexDirection: 'column', gap: '1rem' }}>
                <div style={{ padding: '1rem', background: '#fed7d7', borderRadius: '4px', borderLeft: '4px solid #e53e3e' }}>
                    <strong>HIGH TRAFFIC:</strong> College Road Junction exceeding capacity.
                </div>
                <div style={{ padding: '1rem', background: '#feebc8', borderRadius: '4px', borderLeft: '4px solid #dd6b20' }}>
                    <strong>CROWD ALERT:</strong> Unusual density detected at Goda Ghat.
                </div>
             </div>
          ) : (
            <p>No unread alerts.</p>
          )}
        </Card>
      </div>
    </div>
  );
};

export default GovDashboard;
