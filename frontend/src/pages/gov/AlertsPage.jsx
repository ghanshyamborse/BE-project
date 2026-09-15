import React, { useState, useEffect } from 'react';
import Card from '../../components/Card';
import { api } from '../../services/api';

const AlertsPage = () => {
  const [alerts, setAlerts] = useState([]);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    const fetchAlerts = async () => {
      try {
        const response = await api.get('/alerts');
        setAlerts(response.data);
      } catch (error) {
        console.error('Failed to fetch alerts:', error);
      } finally {
        setLoading(false);
      }
    };

    fetchAlerts();
  }, []);

  const getSeverityStyle = (severity) => {
      switch(severity) {
          case 'high': return { bg: '#fed7d7', color: '#c53030', border: '#feb2b2' };
          case 'moderate': return { bg: '#feebc8', color: '#dd6b20', border: '#fbd38d' };
          default: return { bg: '#c6f6d5', color: '#2f855a', border: '#9ae6b4' };
      }
  };

  return (
    <div style={{ padding: '1rem' }}>
      <header style={{ marginBottom: '2rem' }}>
        <h1 style={{ margin: 0, color: 'var(--primary-color)' }}>System Alerts</h1>
        <p style={{ color: '#666', marginTop: '0.5rem' }}>Automated alerts from ITME and IPSME.</p>
      </header>

      <Card>
        {loading ? (
            <p>Loading alerts...</p>
        ) : alerts.length === 0 ? (
            <p>No active alerts.</p>
        ) : (
            <div style={{ display: 'flex', flexDirection: 'column', gap: '1rem' }}>
                {alerts.map(alert => {
                    const style = getSeverityStyle(alert.severity);
                    return (
                        <div key={alert.id} style={{ 
                            padding: '1rem', 
                            backgroundColor: style.bg,
                            border: `1px solid ${style.border}`,
                            borderLeft: `4px solid ${style.color}`,
                            borderRadius: '4px',
                            display: 'flex',
                            justifyContent: 'space-between',
                            alignItems: 'center',
                            opacity: alert.is_read ? 0.6 : 1
                        }}>
                            <div>
                                <h4 style={{ margin: '0 0 0.25rem 0', color: style.color }}>
                                    {alert.domain.toUpperCase()}: {alert.title}
                                </h4>
                                {alert.message && <p style={{ margin: '0 0 0.5rem 0', fontSize: '0.9rem' }}>{alert.message}</p>}
                                <small style={{ color: '#666' }}>{new Date(alert.created_at).toLocaleString()}</small>
                            </div>
                            {!alert.is_read && (
                                <button className="btn" style={{ padding: '0.25rem 0.5rem', fontSize: '0.85rem' }}>
                                    Mark Read
                                </button>
                            )}
                        </div>
                    );
                })}
            </div>
        )}
      </Card>
    </div>
  );
};

export default AlertsPage;
