import React from 'react';
import { BrowserRouter as Router, Routes, Route, Navigate } from 'react-router-dom';
import { AuthProvider } from './context/AuthContext';
import ProtectedRoute from './components/ProtectedRoute';
import MainLayout from './components/MainLayout';
import Login from './pages/auth/Login';

// Import Gov Pages
import GovDashboard from './pages/gov/Dashboard';
import TrafficMonitoring from './pages/gov/TrafficMonitoring';
import CrowdMonitoring from './pages/gov/CrowdMonitoring';
import EventsPage from './pages/gov/EventsPage';
import AlertsPage from './pages/gov/AlertsPage';
import ReportsPage from './pages/gov/ReportsPage';

// Import Citizen Pages
import CitizenDashboard from './pages/citizen/Dashboard';
import CitizenRoutes from './pages/citizen/CitizenRoutes';
import CitizenEvents from './pages/citizen/CitizenEvents';

function App() {
  return (
    <AuthProvider>
      <Router>
        <Routes>
          {/* Public Routes */}
          <Route path="/login" element={<Login />} />
          <Route path="/" element={<Navigate to="/login" replace />} />

          {/* Government Routes */}
          <Route element={<ProtectedRoute allowedRoles={['administrator', 'government']} />}>
            <Route path="/gov" element={<MainLayout isGov={true}><GovDashboard /></MainLayout>} />
            <Route path="/gov/traffic" element={<MainLayout isGov={true}><TrafficMonitoring /></MainLayout>} />
            <Route path="/gov/crowd" element={<MainLayout isGov={true}><CrowdMonitoring /></MainLayout>} />
            <Route path="/gov/events" element={<MainLayout isGov={true}><EventsPage /></MainLayout>} />
            <Route path="/gov/alerts" element={<MainLayout isGov={true}><AlertsPage /></MainLayout>} />
            <Route path="/gov/reports" element={<MainLayout isGov={true}><ReportsPage /></MainLayout>} />
          </Route>

          {/* Citizen Routes */}
          <Route element={<ProtectedRoute allowedRoles={['citizen', 'administrator', 'government']} />}>
            <Route path="/citizen" element={<MainLayout isGov={false}><CitizenDashboard /></MainLayout>} />
            <Route path="/citizen/routes" element={<MainLayout isGov={false}><CitizenRoutes /></MainLayout>} />
            <Route path="/citizen/events" element={<MainLayout isGov={false}><CitizenEvents /></MainLayout>} />
          </Route>

        </Routes>
      </Router>
    </AuthProvider>
  );
}

export default App;
