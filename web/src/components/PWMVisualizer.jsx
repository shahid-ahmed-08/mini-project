import React from 'react'

function PWMVisualizer({ vd, vq, maxVoltage = 50 }) {
  const vdPercent = Math.abs((vd / maxVoltage) * 100)
  const vqPercent = Math.abs((vq / maxVoltage) * 100)

  return (
    <div style={{ padding: '20px', background: 'white', borderRadius: '8px', margin: '10px' }}>
      <h3>PWM Visualization</h3>
      <div style={{ marginBottom: '15px' }}>
        <div style={{ display: 'flex', justifyContent: 'space-between', marginBottom: '5px' }}>
          <span>Vd: {vd.toFixed(2)} V</span>
          <span>{vdPercent.toFixed(1)}%</span>
        </div>
        <div
          style={{
            width: '100%',
            height: '30px',
            background: '#e0e0e0',
            borderRadius: '4px',
            overflow: 'hidden',
            position: 'relative'
          }}
        >
          <div
            style={{
              width: `${Math.min(vdPercent, 100)}%`,
              height: '100%',
              background: vd >= 0 ? '#4caf50' : '#f44336',
              transition: 'width 0.1s ease'
            }}
          />
        </div>
      </div>
      <div>
        <div style={{ display: 'flex', justifyContent: 'space-between', marginBottom: '5px' }}>
          <span>Vq: {vq.toFixed(2)} V</span>
          <span>{vqPercent.toFixed(1)}%</span>
        </div>
        <div
          style={{
            width: '100%',
            height: '30px',
            background: '#e0e0e0',
            borderRadius: '4px',
            overflow: 'hidden',
            position: 'relative'
          }}
        >
          <div
            style={{
              width: `${Math.min(vqPercent, 100)}%`,
              height: '100%',
              background: vq >= 0 ? '#4caf50' : '#f44336',
              transition: 'width 0.1s ease'
            }}
          />
        </div>
      </div>
    </div>
  )
}

export default PWMVisualizer

