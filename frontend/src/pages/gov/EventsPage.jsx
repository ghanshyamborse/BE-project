import React, { useState, useEffect } from 'react';
import Card from '../../components/Card';
import { api } from '../../services/api';

const EventsPage = () => {
  const [events, setEvents] = useState([]);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    const fetchEvents = async () => {
      try {
        const response = await api.get('/events');
        setEvents(response.data);
      } catch (error) {
        console.error('Failed to fetch events:', error);
      } finally {
        setLoading(false);
      }
    };

    fetchEvents();
  }, []);

  return (
    <div style={{ padding: '1rem' }}>
      <header style={{ marginBottom: '2rem', display: 'flex', justifyContent: 'space-between', alignItems: 'center' }}>
        <div>
            <h1 style={{ margin: 0, color: 'var(--primary-color)' }}>Event Management</h1>
            <p style={{ color: '#666', marginTop: '0.5rem' }}>Manage public events and assign monitoring resources.</p>
        </div>
        <button className="btn btn-primary">+ Create Event</button>
      </header>

      <Card>
        {loading ? (
            <p>Loading events...</p>
        ) : events.length === 0 ? (
            <p>No active events.</p>
        ) : (
            <table style={{ width: '100%', borderCollapse: 'collapse' }}>
                <thead>
                    <tr style={{ borderBottom: '2px solid var(--border-color)', textAlign: 'left' }}>
                        <th style={{ padding: '1rem' }}>Name</th>
                        <th style={{ padding: '1rem' }}>Type</th>
                        <th style={{ padding: '1rem' }}>Start Time</th>
                        <th style={{ padding: '1rem' }}>Status</th>
                        <th style={{ padding: '1rem' }}>Actions</th>
                    </tr>
                </thead>
                <tbody>
                    {events.map(event => (
                        <tr key={event.id} style={{ borderBottom: '1px solid var(--border-color)' }}>
                            <td style={{ padding: '1rem' }}>{event.name}</td>
                            <td style={{ padding: '1rem', textTransform: 'capitalize' }}>{event.event_type}</td>
                            <td style={{ padding: '1rem' }}>{new Date(event.start_time).toLocaleString()}</td>
                            <td style={{ padding: '1rem' }}>
                                <span style={{ 
                                    padding: '4px 8px', 
                                    borderRadius: '12px',
                                    fontSize: '0.85rem',
                                    backgroundColor: event.status === 'active' ? '#c6f6d5' : '#e2e8f0',
                                    color: event.status === 'active' ? '#2f855a' : '#4a5568'
                                }}>
                                    {event.status}
                                </span>
                            </td>
                            <td style={{ padding: '1rem' }}>
                                <button className="btn" style={{ padding: '0.25rem 0.5rem', fontSize: '0.85rem', marginRight: '0.5rem' }}>View</button>
                                <button className="btn" style={{ padding: '0.25rem 0.5rem', fontSize: '0.85rem' }}>Monitor</button>
                            </td>
                        </tr>
                    ))}
                </tbody>
            </table>
        )}
      </Card>
    </div>
  );
};

export default EventsPage;
