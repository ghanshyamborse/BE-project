import React, { useState, useEffect } from 'react';
import Card from '../../components/Card';
import { api } from '../../services/api';

const ReportsPage = () => {
  const [reports, setReports] = useState([]);
  const [loading, setLoading] = useState(true);
  const [generating, setGenerating] = useState(false);

  const fetchReports = async () => {
    setLoading(true);
    try {
      const response = await api.get('/reports');
      setReports(response.data);
    } catch (error) {
      console.error('Failed to fetch reports:', error);
    } finally {
      setLoading(false);
    }
  };

  useEffect(() => {
    fetchReports();
  }, []);

  const handleGenerateReport = async () => {
    setGenerating(true);
    try {
      await api.post('/reports', {
          report_type: 'daily_summary',
          domain: 'combined',
          title: `Daily Summary Report - ${new Date().toLocaleDateString()}`,
          period: 'daily'
      });
      fetchReports();
    } catch (error) {
       console.error("Failed to generate report:", error);
       alert("Failed to generate report");
    } finally {
       setGenerating(false);
    }
  };

  return (
    <div style={{ padding: '1rem' }}>
      <header style={{ marginBottom: '2rem', display: 'flex', justifyContent: 'space-between', alignItems: 'center' }}>
        <div>
            <h1 style={{ margin: 0, color: 'var(--primary-color)' }}>Analytics & Reports</h1>
            <p style={{ color: '#666', marginTop: '0.5rem' }}>View and generate system reports.</p>
        </div>
        <button 
           className="btn btn-primary" 
           onClick={handleGenerateReport}
           disabled={generating}
        >
            {generating ? 'Generating...' : '+ Generate Daily Report'}
        </button>
      </header>

      <Card>
        {loading ? (
            <p>Loading reports...</p>
        ) : reports.length === 0 ? (
            <p>No reports generated yet.</p>
        ) : (
            <table style={{ width: '100%', borderCollapse: 'collapse' }}>
                <thead>
                    <tr style={{ borderBottom: '2px solid var(--border-color)', textAlign: 'left' }}>
                        <th style={{ padding: '1rem' }}>Title</th>
                        <th style={{ padding: '1rem' }}>Type</th>
                        <th style={{ padding: '1rem' }}>Domain</th>
                        <th style={{ padding: '1rem' }}>Generated At</th>
                        <th style={{ padding: '1rem' }}>Actions</th>
                    </tr>
                </thead>
                <tbody>
                    {reports.map(report => (
                        <tr key={report.id} style={{ borderBottom: '1px solid var(--border-color)' }}>
                            <td style={{ padding: '1rem' }}>{report.title}</td>
                            <td style={{ padding: '1rem', textTransform: 'capitalize' }}>{report.report_type.replace('_', ' ')}</td>
                            <td style={{ padding: '1rem', textTransform: 'capitalize' }}>{report.domain}</td>
                            <td style={{ padding: '1rem' }}>{new Date(report.created_at).toLocaleString()}</td>
                            <td style={{ padding: '1rem' }}>
                                <button className="btn" style={{ padding: '0.25rem 0.5rem', fontSize: '0.85rem' }}>View PDF</button>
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

export default ReportsPage;
