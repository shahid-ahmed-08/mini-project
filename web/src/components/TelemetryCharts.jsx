import React, { useMemo, useRef, useEffect } from 'react';
import {
  LineChart,
  Line,
  XAxis,
  YAxis,
  CartesianGrid,
  Tooltip,
  Legend,
  ResponsiveContainer
} from 'recharts';

// Throttle updates to 60fps
const useThrottledData = (data, maxPoints = 120) => {
  const frameRef = useRef();
  const dataRef = useRef([]);
  const lastUpdateRef = useRef(0);
  const throttleTime = 1000 / 60; // 60fps

  useEffect(() => {
    const now = Date.now();
    if (now - lastUpdateRef.current >= throttleTime) {
      // Take the most recent N points
      dataRef.current = [...data].slice(-maxPoints);
      lastUpdateRef.current = now;
    } else {
      // Schedule update if not throttled
      if (!frameRef.current) {
        frameRef.current = requestAnimationFrame(() => {
          frameRef.current = null;
          dataRef.current = [...data].slice(-maxPoints);
        });
      }
    }

    return () => {
      if (frameRef.current) {
        cancelAnimationFrame(frameRef.current);
      }
    };
  }, [data, maxPoints]);

  return dataRef.current;
};

const TelemetryCharts = React.memo(function TelemetryCharts({ data = [], maxDataPoints = 120 }) {
  // Use throttled data for smooth rendering
  const displayData = useThrottledData(data, maxDataPoints);
  
  // Memoize chart components to prevent unnecessary re-renders
  const chartProps = useMemo(() => ({
    margin: { top: 5, right: 20, left: 0, bottom: 5 },
    animationDuration: 300,
    animationEasing: 'ease-out'
  }), []);
  
  const lineProps = useMemo(() => ({
    type: 'monotone',
    dot: false,
    isAnimationActive: true,
    animationDuration: 300,
    animationEasing: 'ease-out'
  }), []);

  return (
    <div style={{ display: 'grid', gridTemplateColumns: '1fr 1fr', gap: '20px', padding: '20px' }}>
      <div style={{ background: '#020617', padding: '20px', borderRadius: '12px', border: '1px solid rgba(148, 163, 184, 0.35)' }}>
        <h3 style={{ margin: 0, marginBottom: 8, fontSize: 14, fontWeight: 600, color: '#e5e7eb' }}>Currents (A)</h3>
        <ResponsiveContainer width="100%" height={300}>
          <LineChart data={displayData}>
            <CartesianGrid strokeDasharray="3 3" />
            <XAxis
              dataKey="time"
              label={{ value: 'Time (s)', position: 'insideBottomRight', offset: -5 }}
            />
            <YAxis
              label={{ value: 'Current (A)', angle: -90, position: 'insideLeft' }}
            />
            <Tooltip />
            <Legend />
            <Line dataKey="id" stroke="#8884d8" name="Id" {...lineProps} />
            <Line dataKey="iq" stroke="#82ca9d" name="Iq" {...lineProps} />
          </LineChart>
        </ResponsiveContainer>
      </div>

      <div style={{ background: '#020617', padding: '20px', borderRadius: '12px', border: '1px solid rgba(148, 163, 184, 0.35)' }}>
        <h3 style={{ margin: 0, marginBottom: 8, fontSize: 14, fontWeight: 600, color: '#e5e7eb' }}>Voltages (V)</h3>
        <ResponsiveContainer width="100%" height={300}>
          <LineChart data={displayData}>
            <CartesianGrid strokeDasharray="3 3" />
            <XAxis
              dataKey="time"
              label={{ value: 'Time (s)', position: 'insideBottomRight', offset: -5 }}
            />
            <YAxis
              label={{ value: 'Voltage (V)', angle: -90, position: 'insideLeft' }}
            />
            <Tooltip />
            <Legend />
            <Line dataKey="vd" stroke="#ff7300" name="Vd" {...lineProps} />
            <Line dataKey="vq" stroke="#00ff00" name="Vq" {...lineProps} />
          </LineChart>
        </ResponsiveContainer>
      </div>

      <div style={{ background: '#020617', padding: '20px', borderRadius: '12px', border: '1px solid rgba(148, 163, 184, 0.35)' }}>
        <h3 style={{ margin: 0, marginBottom: 8, fontSize: 14, fontWeight: 600, color: '#e5e7eb' }}>Speed (rad/s)</h3>
        <ResponsiveContainer width="100%" height={300}>
          <LineChart data={displayData}>
            <CartesianGrid strokeDasharray="3 3" />
            <XAxis
              dataKey="time"
              label={{ value: 'Time (s)', position: 'insideBottomRight', offset: -5 }}
            />
            <YAxis
              label={{ value: 'Speed (rad/s)', angle: -90, position: 'insideLeft' }}
            />
            <Tooltip />
            <Legend />
            <Line dataKey="omega_r" stroke="#0088fe" name="Speed" {...lineProps} />
          </LineChart>
        </ResponsiveContainer>
      </div>

      <div style={{ background: '#020617', padding: '20px', borderRadius: '12px', border: '1px solid rgba(148, 163, 184, 0.35)' }}>
        <h3 style={{ margin: 0, marginBottom: 8, fontSize: 14, fontWeight: 600, color: '#e5e7eb' }}>Torque (N⋅m)</h3>
        <ResponsiveContainer width="100%" height={300}>
          <LineChart data={displayData}>
            <CartesianGrid strokeDasharray="3 3" />
            <XAxis
              dataKey="time"
              label={{ value: 'Time (s)', position: 'insideBottomRight', offset: -5 }}
            />
            <YAxis
              label={{ value: 'Torque (Nm)', angle: -90, position: 'insideLeft' }}
            />
            <Tooltip />
            <Legend />
            <Line dataKey="torque" stroke="#ff0000" name="Torque" {...lineProps} />
          </LineChart>
        </ResponsiveContainer>
      </div>
    </div>
  );
});

// Add display name for better debugging
TelemetryCharts.displayName = 'TelemetryCharts';

export default TelemetryCharts;
