import React, { useState } from 'react'
import axios from 'axios'
import { API_BASE_URL } from '../config'

function ScenarioPlayer({ onScenarioLoad }) {
  const [selectedScenario, setSelectedScenario] = useState('')
  const [loading, setLoading] = useState(false)

  const scenarios = [
    { id: 'step_response', name: 'Step Response' },
    { id: 'sine_sweep', name: 'Sine Sweep' },
    { id: 'load_disturbance', name: 'Load Disturbance' }
  ]

  const handleLoadScenario = async () => {
    if (!selectedScenario) return

    setLoading(true)
    try {
      const response = await axios.post(`${API_BASE_URL}/api/scenarios/load`, {
        scenario: selectedScenario
      })
      if (onScenarioLoad) {
        onScenarioLoad(selectedScenario)
      }
      alert(`Scenario loaded: ${selectedScenario}`)
    } catch (error) {
      console.error('Error loading scenario:', error)
      alert('Failed to load scenario')
    } finally {
      setLoading(false)
    }
  }

  return (
    <div style={{ padding: '20px', background: 'white', borderRadius: '8px', margin: '10px' }}>
      <h3>Scenario Player</h3>
      <div style={{ marginBottom: '15px' }}>
        <select
          value={selectedScenario}
          onChange={(e) => setSelectedScenario(e.target.value)}
          style={{ width: '100%', padding: '8px', marginBottom: '10px' }}
        >
          <option value="">Select a scenario...</option>
          {scenarios.map((scenario) => (
            <option key={scenario.id} value={scenario.id}>
              {scenario.name}
            </option>
          ))}
        </select>
        <button
          onClick={handleLoadScenario}
          disabled={!selectedScenario || loading}
          style={{
            width: '100%',
            padding: '10px',
            background: selectedScenario && !loading ? '#2196F3' : '#ccc',
            color: 'white',
            border: 'none',
            borderRadius: '4px',
            cursor: selectedScenario && !loading ? 'pointer' : 'not-allowed'
          }}
        >
          {loading ? 'Loading...' : 'Load Scenario'}
        </button>
      </div>
    </div>
  )
}

export default ScenarioPlayer

