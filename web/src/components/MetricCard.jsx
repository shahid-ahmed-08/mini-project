import React from 'react'

function MetricCard({ title, value, unit = '', color = '#2196F3' }) {
  return (
    <div
      style={{
        background: 'white',
        padding: '20px',
        borderRadius: '8px',
        margin: '10px',
        boxShadow: '0 2px 4px rgba(0,0,0,0.1)',
        borderLeft: `4px solid ${color}`
      }}
    >
      <h4 style={{ margin: '0 0 10px 0', color: '#666', fontSize: '14px' }}>{title}</h4>
      <div style={{ fontSize: '24px', fontWeight: 'bold', color: '#333' }}>
        {typeof value === 'number' ? value.toFixed(3) : value} {unit}
      </div>
    </div>
  )
}

export default MetricCard

