import React, { useMemo } from 'react'
import {
  LineChart,
  Line,
  XAxis,
  YAxis,
  CartesianGrid,
  Tooltip,
  Legend,
  ResponsiveContainer
} from 'recharts'

// Simple visualization of PWM-like duty ratios derived from vd and vq
// This does NOT simulate real switching, but shows duty between 0 and 1 over time.

const PWMView = React.memo(function PWMView({ data = [], vdc = 300, maxDataPoints = 200 }) {
  const displayData = useMemo(() => {
    const clipped = data.slice(-maxDataPoints)
    return clipped.map((p) => {
      const vd = typeof p.vd === 'number' ? p.vd : 0
      const vq = typeof p.vq === 'number' ? p.vq : 0

      const dutyD = 0.5 + vd / (2 * vdc)
      const dutyQ = 0.5 + vq / (2 * vdc)

      return {
        ...p,
        duty_d: Math.max(0, Math.min(1, dutyD)),
        duty_q: Math.max(0, Math.min(1, dutyQ))
      }
    })
  }, [data, vdc, maxDataPoints])

  return (
    <div
      style={{
        display: 'grid',
        gridTemplateColumns: '1fr 1fr',
        gap: '20px',
        padding: '20px'
      }}
    >
      <div
        style={{
          background: '#020617',
          padding: '20px',
          borderRadius: '12px',
          border: '1px solid rgba(148, 163, 184, 0.35)'
        }}
      >
        <h3
          style={{
            margin: 0,
            marginBottom: 8,
            fontSize: 14,
            fontWeight: 600,
            color: '#e5e7eb'
          }}
        >
          PWM Duty (d-axis)
        </h3>
        <ResponsiveContainer width="100%" height={220}>
          <LineChart data={displayData}>
            <CartesianGrid strokeDasharray="3 3" />
            <XAxis
              dataKey="time"
              label={{ value: 'Time (s)', position: 'insideBottomRight', offset: -5 }}
            />
            <YAxis
              domain={[0, 1]}
              label={{ value: 'Duty (0–1)', angle: -90, position: 'insideLeft' }}
            />
            <Tooltip />
            <Legend />
            <Line
              type="monotone"
              dataKey="duty_d"
              stroke="#22c55e"
              name="duty_d"
              dot={false}
              isAnimationActive={false}
            />
          </LineChart>
        </ResponsiveContainer>
      </div>

      <div
        style={{
          background: '#020617',
          padding: '20px',
          borderRadius: '12px',
          border: '1px solid rgba(148, 163, 184, 0.35)'
        }}
      >
        <h3
          style={{
            margin: 0,
            marginBottom: 8,
            fontSize: 14,
            fontWeight: 600,
            color: '#e5e7eb'
          }}
        >
          PWM Duty (q-axis)
        </h3>
        <ResponsiveContainer width="100%" height={220}>
          <LineChart data={displayData}>
            <CartesianGrid strokeDasharray="3 3" />
            <XAxis
              dataKey="time"
              label={{ value: 'Time (s)', position: 'insideBottomRight', offset: -5 }}
            />
            <YAxis
              domain={[0, 1]}
              label={{ value: 'Duty (0–1)', angle: -90, position: 'insideLeft' }}
            />
            <Tooltip />
            <Legend />
            <Line
              type="monotone"
              dataKey="duty_q"
              stroke="#3b82f6"
              name="duty_q"
              dot={false}
              isAnimationActive={false}
            />
          </LineChart>
        </ResponsiveContainer>
      </div>
    </div>
  )
})

PWMView.displayName = 'PWMView'

export default PWMView
