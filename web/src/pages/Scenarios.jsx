import React from 'react'
import ScenarioPlayer from '../components/ScenarioPlayer'

function Scenarios() {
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
      <header style={{ marginBottom: '24px' }}>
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
          IPMSM Scenario Laboratory
        </h1>
        <p style={{ marginTop: '8px', color: '#9ca3af', fontSize: '14px', maxWidth: '640px' }}>
          Configure and play predefined operating scenarios to stress-test the IPMSM control
          loop under different reference profiles and load conditions.
        </p>
      </header>

      <div
        style={{
          display: 'grid',
          gridTemplateColumns: 'minmax(0, 2fr) minmax(0, 3fr)',
          gap: '24px',
          alignItems: 'flex-start'
        }}
      >
        {/* Left column – scenario player */}
        <div
          style={{
            background: 'rgba(15, 23, 42, 0.85)',
            borderRadius: '16px',
            border: '1px solid rgba(148, 163, 184, 0.35)',
            boxShadow: '0 20px 40px rgba(15, 23, 42, 0.7)',
            padding: '20px',
            backdropFilter: 'blur(18px)'
          }}
        >
          <h2
            style={{
              marginTop: 0,
              marginBottom: '12px',
              fontSize: '20px',
              fontWeight: 600,
              color: '#e5e7eb'
            }}
          >
            Scenario Player
          </h2>
          <p style={{ marginTop: 0, marginBottom: '16px', color: '#9ca3af', fontSize: '13px' }}>
            Select a scenario and load it into the controller. Once loaded, switch back to the
            dashboard to observe the control response in real time.
          </p>

          <ScenarioPlayer />
        </div>

        {/* Right column – scenario descriptions */}
        <div
          style={{
            display: 'flex',
            flexDirection: 'column',
            gap: '16px'
          }}
        >
          <div
            style={{
              background: 'rgba(15, 23, 42, 0.85)',
              borderRadius: '16px',
              border: '1px solid rgba(148, 163, 184, 0.35)',
              boxShadow: '0 20px 40px rgba(15, 23, 42, 0.7)',
              padding: '20px',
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
              Available Scenarios
            </h2>
            <ul style={{ listStyle: 'none', padding: 0, margin: 0, fontSize: '14px' }}>
              <li style={{ marginBottom: '12px' }}>
                <div style={{ fontWeight: 600, color: '#e5e7eb' }}>Step Response</div>
                <div style={{ color: '#9ca3af' }}>
                  Rapid changes in reference currents (Id/Iq) to probe transient behavior and
                  settling time.
                </div>
              </li>
              <li style={{ marginBottom: '12px' }}>
                <div style={{ fontWeight: 600, color: '#e5e7eb' }}>Sine Sweep</div>
                <div style={{ color: '#9ca3af' }}>
                  Sinusoidal reference profiles over a range of frequencies to study bandwidth
                  and tracking performance.
                </div>
              </li>
              <li>
                <div style={{ fontWeight: 600, color: '#e5e7eb' }}>Load Disturbance</div>
                <div style={{ color: '#9ca3af' }}>
                  Step changes in load torque to evaluate disturbance rejection and torque ripple
                  under perturbations.
                </div>
              </li>
            </ul>
          </div>

          <div
            style={{
              background: 'rgba(15, 23, 42, 0.85)',
              borderRadius: '16px',
              border: '1px solid rgba(148, 163, 184, 0.25)',
              padding: '16px',
              backdropFilter: 'blur(18px)',
              fontSize: '13px',
              color: '#9ca3af'
            }}
          >
            <strong style={{ color: '#e5e7eb' }}>Tip:</strong> For each loaded scenario, keep the
            dashboard open on a second tab or monitor to correlate reference profiles, measured
            currents, speed and torque with the scenario description.
          </div>
        </div>
      </div>
    </div>
  )
}

export default Scenarios

