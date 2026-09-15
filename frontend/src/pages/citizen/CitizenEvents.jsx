import React, { useState, useEffect } from 'react';
import Card from '../../components/Card';
import { api } from '../../services/api';

const CitizenEvents = () => {
  const [events, setEvents] = useState([]);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    const fetchEvents = async () => {
      try {
        const response = await api.get('/events');
        // Only show active or upcoming events to citizens
        const publicEvents = response.data.filter(e => e.status !== 'completed' && e.status !== 'cancelled');
        setEvents(publicEvents);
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
      <header style={{ marginBottom: '2rem' }}>
        <h1 style={{ margin: 0, color: 'var(--primary-color)' }}>Public Events</h1>
        <p style={{ color: '#666', marginTop: '0.5rem' }}>Information on ongoing and upcoming public gatherings.</p>
      </header>

      <div style={{ display: 'flex', flexDirection: 'column', gap: '1.5rem' }}>
        {loading ? (
            <p>Loading events...</p>
        ) : events.length === 0 ? (
            <Card><p>No public events scheduled at this time.</p></Card>
        ) : (
            events.map(event => (
                <Card key={event.id} title={event.name}>
                    <div style={{ display: 'grid', gridTemplateColumns: '1fr 1fr', gap: '1rem' }}>
                        <div>
                            <p><strong>Type:</strong> <span style={{ textTransform: 'capitalize' }}>{event.event_type}</span></p>
                            <p><strong>Date:</strong> {new Date(event.start_time).toLocaleDateString()}</p>
                            <p><strong>Expected Crowd:</strong> {event.expected_crowd || 'Unknown'}</p>
                            <p><strong>Status:</strong> {event.status.toUpperCase()}</p>
                        </div>
                        <div>
                            <p><strong>Description:</strong></p>
                            <p>{event.description || 'No description provided.'}</p>
                            
                            <div style={{ marginTop: '1rem', padding: '1rem', backgroundColor: '#e2e8f0', borderRadius: '4px' }}>
                                <strong>Advisory:</strong> Please expect moderate traffic delays in this area during the event. Consider using the Smart Route Finder.
                            </div>
                        </div>
                    </div>
                </Card>
            ))
        )}
      </div>
    </div>
  );
};

export default CitizenEvents;
