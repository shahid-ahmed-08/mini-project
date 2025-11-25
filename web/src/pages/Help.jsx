import React from 'react'
import { Link } from 'react-router-dom'

function Help() {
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
          Help & Overview
        </h1>
        <p style={{ marginTop: '8px', color: '#9ca3af', fontSize: '14px', maxWidth: '720px' }}>
          This page explains what this dashboard does and gives you simple steps to run
          experiments, even if you are new to IPMSM control.
        </p>
      </header>

      <div
        style={{
          display: 'grid',
          gridTemplateColumns: 'minmax(0, 3fr) minmax(0, 2fr)',
          gap: '24px',
          alignItems: 'flex-start'
        }}
      >
        {/* Left: explanation */}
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
          <h2 style={{ marginTop: 0, marginBottom: '12px', fontSize: '18px' }}>1. What is this dashboard?</h2>
          <p style={{ color: '#cbd5f5', fontSize: '14px' }}>
            This dashboard shows a real-time simulation of an{' '}
            <strong>Interior Permanent Magnet Synchronous Motor (IPMSM)</strong> that is
            controlled by an advanced controller. You can start and stop the control loop,
            change test scenarios, and watch how the motor currents, voltages, speed and
            torque respond.
          </p>

          <h2 style={{ marginTop: '20px', marginBottom: '8px', fontSize: '18px' }}>
            2. Main areas of the app
          </h2>
          <ul style={{ paddingLeft: '18px', fontSize: '14px', color: '#cbd5f5' }}>
            <li style={{ marginBottom: '8px' }}>
              <strong>Control Panel (top of Dashboard)</strong> – buttons to
              <em> Start</em> and <em>Stop</em> the control loop.
            </li>
            <li style={{ marginBottom: '8px' }}>
              <strong>Current Values (Dashboard)</strong> – live numeric values of Id, Iq,
              speed and torque.
            </li>
            <li style={{ marginBottom: '8px' }}>
              <strong>System Status (Dashboard)</strong> – WebSocket connection indicator and
              number of telemetry data points.
            </li>
            <li style={{ marginBottom: '8px' }}>
              <strong>Telemetry Graphs (Dashboard)</strong> – time plots of currents,
              voltages, speed and torque vs time.
            </li>
            <li>
              <strong>Scenarios page</strong> – choose predefined operating scenarios (step
              response, sine sweep, load disturbance) and load them into the controller.
            </li>
          </ul>

          <h2 style={{ marginTop: '20px', marginBottom: '8px', fontSize: '18px' }}>
            3. How to run a simple test
          </h2>
          <ol style={{ paddingLeft: '18px', fontSize: '14px', color: '#cbd5f5' }}>
            <li style={{ marginBottom: '6px' }}>Go to the <strong>Dashboard</strong> page.</li>
            <li style={{ marginBottom: '6px' }}>
              Check that <strong>WebSocket Status</strong> shows
              <span style={{ color: '#22c55e' }}> Connected</span>.
            </li>
            <li style={{ marginBottom: '6px' }}>
              Click <strong>Start</strong> in the Control Panel. The currents, voltages,
              speed and torque should begin to move.
            </li>
            <li style={{ marginBottom: '6px' }}>
              Watch the <strong>Current Values</strong> cards and the
              <strong> Telemetry Graphs</strong> to see how the motor responds.
            </li>
            <li style={{ marginBottom: '6px' }}>
              To try a scenario, go to the <strong>Scenarios</strong> page, select a
              scenario and click <strong>Load Scenario</strong>, then come back to the
              Dashboard and observe the response.
            </li>
            <li>When finished, press <strong>Stop</strong> in the Control Panel.</li>
          </ol>
        </div>

        {/* Right: quick legend / tips */}
        <div style={{ display: 'flex', flexDirection: 'column', gap: '16px' }}>
          <div
            style={{
              background: 'rgba(15, 23, 42, 0.85)',
              borderRadius: '16px',
              border: '1px solid rgba(148, 163, 184, 0.35)',
              boxShadow: '0 20px 40px rgba(15, 23, 42, 0.7)',
              padding: '16px',
              backdropFilter: 'blur(18px)',
              fontSize: '14px',
              color: '#cbd5f5'
            }}
          >
            <h2 style={{ marginTop: 0, marginBottom: '8px', fontSize: '16px' }}>
              Variable legend
            </h2>
            <ul style={{ paddingLeft: '18px', margin: 0 }}>
              <li>
                <strong>Id (A)</strong> – d-axis current (related to flux).
              </li>
              <li>
                <strong>Iq (A)</strong> – q-axis current (main contributor to torque).
              </li>
              <li>
                <strong>Vd, Vq (V)</strong> – voltage commands sent to the motor model.
              </li>
              <li>
                <strong>Speed (rad/s)</strong> – electrical rotor speed.
              </li>
              <li>
                <strong>Torque (Nm)</strong> – electromagnetic torque produced by the motor.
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
            <p style={{ marginTop: 0 }}>
              <strong>Shortcuts:</strong>
            </p>
            <ul style={{ paddingLeft: '18px', margin: 0 }}>
              <li>
                Go to <Link to="/" style={{ color: '#38bdf8' }}>Dashboard</Link> to see
                live plots.
              </li>
              <li>
                Go to <Link to="/scenarios" style={{ color: '#38bdf8' }}>Scenarios</Link> to
                load predefined tests.
              </li>
            </ul>
          </div>
        </div>
      </div>
    </div>
  )
}

export default Help
