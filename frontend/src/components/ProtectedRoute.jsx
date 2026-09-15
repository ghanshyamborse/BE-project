import React from 'react';
import { Navigate, Outlet } from 'react-router-dom';
import { useAuth } from '../context/AuthContext';

const ProtectedRoute = ({ allowedRoles }) => {
  const { user, loading, isAuthenticated } = useAuth();

  if (loading) {
    return <div>Loading...</div>; // Could be a nice spinner component
  }

  if (!isAuthenticated) {
    // Redirect to login if not authenticated
    return <Navigate to="/login" replace />;
  }

  if (allowedRoles && !allowedRoles.includes(user.role)) {
    // Redirect if role is not allowed
    // E.g., citizen tries to access gov dashboard
    if (user.role === 'citizen') {
      return <Navigate to="/citizen" replace />;
    } else {
      return <Navigate to="/gov" replace />;
    }
  }

  return <Outlet />;
};

export default ProtectedRoute;
