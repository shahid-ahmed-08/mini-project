import React, { useState } from 'react'

function VoltageSliders({ onVoltageChange, disabled = false }) {
  const [vd, setVd] = useState(0)
  const [vq, setVq] = useState(0)

  const handleVdChange = (e) => {
    const value = parseFloat(e.target.value)
    setVd(value)
    onVoltageChange({ vd: value, vq })
  }

  const handleVqChange = (e) => {
    const value = parseFloat(e.target.value)
    setVq(value)
    onVoltageChange({ vd, vq: value })
  }

  return (
    <div style={{ padding: '20px', background: 'white', borderRadius: '8px', margin: '10px' }}>
      <h3>Voltage Control</h3>
      <div style={{ marginBottom: '15px' }}>
        <label>
          Vd (V): {vd.toFixed(2)}
          <input
            type="range"
            min="-50"
            max="50"
            step="0.1"
            value={vd}
            onChange={handleVdChange}
            disabled={disabled}
            style={{ width: '100%', marginTop: '5px' }}
          />
        </label>
      </div>
      <div>
        <label>
          Vq (V): {vq.toFixed(2)}
          <input
            type="range"
            min="-50"
            max="50"
            step="0.1"
            value={vq}
            onChange={handleVqChange}
            disabled={disabled}
            style={{ width: '100%', marginTop: '5px' }}
          />
        </label>
      </div>
    </div>
  )
}

export default VoltageSliders

