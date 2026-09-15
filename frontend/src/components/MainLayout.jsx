import React from 'react';
import { Link, useNavigate, useLocation } from 'react-router-dom';
import { useAuth } from '../context/AuthContext';
import './MainLayout.css';

const MainLayout = ({ children, isGov = false }) => {
  const { user, logout } = useAuth();
  const navigate = useNavigate();
  const location = useLocation();

  const handleLogout = () => {
    logout();
    navigate('/login');
  };

  const govLinks = [
    { path: '/gov', label: 'Dashboard' },
    { path: '/gov/traffic', label: 'Traffic' },
    { path: '/gov/crowd', label: 'Crowd' },
    { path: '/gov/events', label: 'Events' },
    { path: '/gov/alerts', label: 'Alerts' },
  ];

  const citizenLinks = [
    { path: '/citizen', label: 'Overview' },
    { path: '/citizen/routes', label: 'Routes' },
    { path: '/citizen/events', label: 'Public Events' },
  ];

  const links = isGov ? govLinks : citizenLinks;

  return (
    <div className="layout-container">
      <nav className="sidebar">
        <div className="sidebar-header">
          <h2>Nashik Smart City</h2>
          <span className="badge">{isGov ? 'Government' : 'Citizen'}</span>
        </div>
        
        <ul className="nav-links">
          {links.map((link) => (
            <li key={link.path}>
              <Link 
                to={link.path} 
                className={location.pathname === link.path ? 'active' : ''}
              >
                {link.label}
              </Link>
            </li>
          ))}
        </ul>
        
        <div className="sidebar-footer">
          {user ? (
            <>
              <div className="user-info">Logged in as: {user.username}</div>
              <button onClick={handleLogout} className="btn-logout">Logout</button>
            </>
          ) : (
            <Link to="/login" className="btn-login">Sign In</Link>
          )}
        </div>
      </nav>
      
      <main className="main-content">
        {children}
      </main>
    </div>
  );
};

export default MainLayout;
