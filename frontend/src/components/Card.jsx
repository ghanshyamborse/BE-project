import React from 'react';

const Card = ({ title, children, action, className = '' }) => {
  return (
    <div className={`card ${className}`} style={{
      background: 'white',
      borderRadius: '8px',
      boxShadow: '0 1px 3px rgba(0,0,0,0.1)',
      overflow: 'hidden',
      display: 'flex',
      flexDirection: 'column',
      height: '100%'
    }}>
      {title && (
        <div className="card-header" style={{
          padding: '1.25rem 1.5rem',
          borderBottom: '1px solid var(--border-color)',
          display: 'flex',
          justifyContent: 'space-between',
          alignItems: 'center'
        }}>
          <h3 style={{ margin: 0, fontSize: '1.1rem', color: 'var(--primary-color)' }}>{title}</h3>
          {action && <div>{action}</div>}
        </div>
      )}
      <div className="card-body" style={{ padding: '1.5rem', flex: 1 }}>
        {children}
      </div>
    </div>
  );
};

export const StatCard = ({ title, value, subtitle, icon, trend }) => (
    <Card>
        <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'flex-start' }}>
            <div>
                <h4 style={{ margin: '0 0 0.5rem 0', color: '#666', fontWeight: 'normal', fontSize: '0.9rem' }}>{title}</h4>
                <div style={{ fontSize: '2rem', fontWeight: 'bold', color: 'var(--text-color)' }}>{value}</div>
                {subtitle && <div style={{ fontSize: '0.8rem', color: '#888', marginTop: '0.5rem' }}>{subtitle}</div>}
                
                {trend && (
                    <div style={{ 
                        marginTop: '0.5rem', 
                        fontSize: '0.85rem',
                        display: 'inline-flex',
                        alignItems: 'center',
                        padding: '2px 8px',
                        borderRadius: '12px',
                        backgroundColor: trend === 'up' ? '#c6f6d5' : '#fed7d7',
                        color: trend === 'up' ? '#2f855a' : '#c53030'
                    }}>
                        {trend === 'up' ? '↑ Increasing' : '↓ Decreasing'}
                    </div>
                )}
            </div>
            {icon && (
                <div style={{ 
                    padding: '12px', 
                    backgroundColor: 'var(--secondary-color)', 
                    borderRadius: '8px',
                    color: 'var(--primary-color)'
                }}>
                    {icon}
                </div>
            )}
        </div>
    </Card>
);

export default Card;
