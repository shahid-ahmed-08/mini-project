import React, { useState, useEffect, useCallback, useRef } from 'react';
import { Link } from 'react-router-dom';
import { useWebSocket } from '../hooks/useWebSocket';
import TelemetryCharts from '../components/TelemetryCharts';
import PWMView from '../components/PWMView';
import ControlPanel from '../components/ControlPanel';
import { API_BASE_URL } from '../config';
import { Card, CardContent, CardHeader, CardTitle } from '../components/Card';

// Maximum number of data points to keep in memory
const MAX_DATA_POINTS = 500;

function Dashboard() {
  const [telemetryData, setTelemetryData] = useState([]);
  const [currentTelemetry, setCurrentTelemetry] = useState({
    id: 0, iq: 0, vd: 0, vq: 0, omega_r: 0, theta_r: 0, torque: 0
  });
  
  // Use a ref to avoid re-renders when updating telemetry
  const telemetryRef = useRef([]);
  
  // Handle incoming WebSocket messages
  const handleMessage = useCallback((data) => {
    if (data.type === 'telemetry') {
      const timestamp = data.timestamp || Date.now();
      const newDataPoint = {
        time: timestamp / 1000, // Convert to seconds for better x-axis display
        ...data.data
      };

      // Debug: inspect incoming telemetry (including omega_r and torque)
      // Open browser devtools -> Console to see these logs
      console.log('Telemetry sample:', newDataPoint);

      // Update current telemetry
      setCurrentTelemetry(prev => ({
        ...prev,
        ...data.data,
        time: timestamp
      }));

      // Update telemetry data array (limit size for performance)
      telemetryRef.current = [...telemetryRef.current, newDataPoint].slice(-MAX_DATA_POINTS);

      // Batch state updates for better performance
      if (telemetryRef.current.length % 10 === 0) {
        setTelemetryData(telemetryRef.current);
      }
    }
  }, []);
  
  // Initialize WebSocket connection
  const { isConnected } = useWebSocket(handleMessage);
  
  // Update telemetry data periodically to prevent memory leaks
  useEffect(() => {
    const interval = setInterval(() => {
      if (telemetryRef.current.length > 0) {
        setTelemetryData([...telemetryRef.current]);
      }
    }, 100);
    
    return () => clearInterval(interval);
  }, []);

  const handleReferenceChange = useCallback((idRef, iqRef) => {
    // No-op for now as we're not using this in the current UI
    // This can be implemented if needed for future features
  }, []);

  return (
    <div
      style={{
        minHeight: '100vh',
        padding: '24px',
        background: 'radial-gradient(circle at top left, #1e293b, #020617)',
        color: '#e5e7eb',
        boxSizing: 'border-box'
      }}
    >
      <header style={{ marginBottom: '24px', display: 'flex', justifyContent: 'space-between', alignItems: 'flex-end' }}>
        <div>
          <h1
            style={{
              fontSize: '28px',
              fontWeight: 700,
              margin: 0,
              backgroundImage: 'linear-gradient(to right, #38bdf8, #a855f7)',
              WebkitBackgroundClip: 'text',
              color: 'transparent'
            }}
          >
            IPMSM Control Dashboard
          </h1>
          <p style={{ marginTop: '8px', color: '#9ca3af', fontSize: '14px', maxWidth: '640px' }}>
            Real-time monitoring of IPMSM currents, voltages, speed and torque under closed-loop
            control.
          </p>
        </div>
        <nav style={{ display: 'flex', gap: '12px', fontSize: '13px' }}>
          <Link to="/" style={{ color: '#e5e7eb', textDecoration: 'none' }}>Dashboard</Link>
          <Link to="/scenarios" style={{ color: '#9ca3af', textDecoration: 'none' }}>Scenarios</Link>
          <Link to="/help" style={{ color: '#38bdf8', textDecoration: 'none' }}>Help</Link>
        </nav>
      </header>

      {/* Control Panel */}
      <div
        style={{
          marginBottom: '20px',
          background: 'rgba(15, 23, 42, 0.85)',
          borderRadius: '16px',
          border: '1px solid rgba(148, 163, 184, 0.35)',
          boxShadow: '0 20px 40px rgba(15, 23, 42, 0.7)',
          padding: '16px',
          backdropFilter: 'blur(18px)'
        }}
      >
        <ControlPanel />
      </div>

      {/* Top row: Current Values + System Status side-by-side */}
      <div
        style={{
          display: 'grid',
          gridTemplateColumns: 'minmax(0, 3fr) minmax(0, 2fr)',
          gap: '20px',
          marginBottom: '20px',
          alignItems: 'stretch'
        }}
      >
        {/* Current Values */}
        <div
          style={{
            background: 'rgba(15, 23, 42, 0.85)',
            borderRadius: '16px',
            border: '1px solid rgba(148, 163, 184, 0.35)',
            boxShadow: '0 20px 40px rgba(15, 23, 42, 0.7)',
            padding: '16px',
            backdropFilter: 'blur(18px)'
          }}
        >
          <h2
            style={{
              marginTop: 0,
              marginBottom: '12px',
              fontSize: '18px',
              fontWeight: 600,
              color: '#e5e7eb'
            }}
          >
            Current Values
          </h2>
          <div
            style={{
              display: 'grid',
              gridTemplateColumns: 'repeat(2, minmax(0, 1fr))',
              gap: '12px'
            }}
          >
            <div
              style={{
                background: 'rgba(15, 23, 42, 0.9)',
                borderRadius: '12px',
                padding: '12px'
              }}
            >
              <p style={{ fontSize: '12px', color: '#9ca3af', margin: 0 }}>Id (A)</p>
              <p
                style={{
                  margin: '4px 0 0 0',
                  fontSize: '22px',
                  fontFamily: 'monospace',
                  color: '#38bdf8'
                }}
              >
                {currentTelemetry.id?.toFixed(3) || '0.000'}
              </p>
            </div>
            <div
              style={{
                background: 'rgba(15, 23, 42, 0.9)',
                borderRadius: '12px',
                padding: '12px'
              }}
            >
              <p style={{ fontSize: '12px', color: '#9ca3af', margin: 0 }}>Iq (A)</p>
              <p
                style={{
                  margin: '4px 0 0 0',
                  fontSize: '22px',
                  fontFamily: 'monospace',
                  color: '#22c55e'
                }}
              >
                {currentTelemetry.iq?.toFixed(3) || '0.000'}
              </p>
            </div>
            <div
              style={{
                background: 'rgba(15, 23, 42, 0.9)',
                borderRadius: '12px',
                padding: '12px'
              }}
            >
              <p style={{ fontSize: '12px', color: '#9ca3af', margin: 0 }}>Speed (rad/s)</p>
              <p
                style={{
                  margin: '4px 0 0 0',
                  fontSize: '22px',
                  fontFamily: 'monospace',
                  color: '#a855f7'
                }}
              >
                {currentTelemetry.omega_r?.toFixed(2) || '0.00'}
              </p>
            </div>
            <div
              style={{
                background: 'rgba(15, 23, 42, 0.9)',
                borderRadius: '12px',
                padding: '12px'
              }}
            >
              <p style={{ fontSize: '12px', color: '#9ca3af', margin: 0 }}>Torque (Nm)</p>
              <p
                style={{
                  margin: '4px 0 0 0',
                  fontSize: '22px',
                  fontFamily: 'monospace',
                  color: '#f97373'
                }}
              >
                {currentTelemetry.torque?.toFixed(3) || '0.000'}
              </p>
            </div>
          </div>
        </div>

        {/* System Status */}
        <div
          style={{
            background: 'rgba(15, 23, 42, 0.85)',
            borderRadius: '16px',
            border: '1px solid rgba(148, 163, 184, 0.35)',
            boxShadow: '0 20px 40px rgba(15, 23, 42, 0.7)',
            padding: '16px',
            backdropFilter: 'blur(18px)'
          }}
        >
          <h2
            style={{
              marginTop: 0,
              marginBottom: '12px',
              fontSize: '18px',
              fontWeight: 600,
              color: '#e5e7eb'
            }}
          >
            System Status
          </h2>
          <div style={{ display: 'flex', flexDirection: 'column', gap: '12px' }}>
            <div
              style={{
                display: 'flex',
                alignItems: 'center',
                justifyContent: 'space-between'
              }}
            >
              <span style={{ color: '#9ca3af', fontSize: '14px' }}>WebSocket Status</span>
              <div style={{ display: 'flex', alignItems: 'center' }}>
                <div
                  style={{
                    width: '8px',
                    height: '8px',
                    borderRadius: '9999px',
                    marginRight: '6px',
                    backgroundColor: isConnected ? '#22c55e' : '#ef4444'
                  }}
                />
                <span style={{ fontSize: '13px', fontWeight: 500 }}>
                  {isConnected ? 'Connected' : 'Disconnected'}
                </span>
              </div>
            </div>
            <div
              style={{
                marginTop: '8px',
                paddingTop: '8px',
                borderTop: '1px solid rgba(55, 65, 81, 0.8)'
              }}
            >
              <p style={{ margin: 0, fontSize: '13px', color: '#9ca3af' }}>Data Points</p>
              <p
                style={{
                  margin: '4px 0 0 0',
                  fontSize: '18px',
                  fontFamily: 'monospace'
                }}
              >
                {telemetryData.length}
              </p>
            </div>
          </div>
        </div>
      </div>

      {/* Bottom: full-width telemetry charts */}
      <div
        style={{
          background: 'rgba(15, 23, 42, 0.85)',
          borderRadius: '16px',
          border: '1px solid rgba(148, 163, 184, 0.35)',
          boxShadow: '0 20px 40px rgba(15, 23, 42, 0.7)',
          padding: '16px',
          backdropFilter: 'blur(18px)'
        }}
      >
        <h2
          style={{
            marginTop: 0,
            marginBottom: '12px',
            fontSize: '18px',
            fontWeight: 600,
            color: '#e5e7eb'
          }}
        >
          Telemetry Graphs
        </h2>
        <div
          style={{
            backgroundColor: '#0f172a',
            borderRadius: '12px',
            overflow: 'hidden'
          }}
        >
          <TelemetryCharts data={telemetryData} maxDataPoints={200} />
        </div>
        <div style={{ marginTop: 12 }}>
          <p style={{ margin: '0 0 8px 0', fontSize: 12, color: '#9ca3af' }}>
            PWM view shows approximate duty ratios derived from vd and vq (not raw switching
            waveforms).
          </p>
          <PWMView data={telemetryData} maxDataPoints={200} />
        </div>
      </div>
    </div>
  );
}

export default Dashboard;
