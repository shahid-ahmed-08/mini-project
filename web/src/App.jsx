import React from 'react'
import { BrowserRouter as Router, Routes, Route } from 'react-router-dom'
import Dashboard from './pages/Dashboard'
import Scenarios from './pages/Scenarios'
import Help from './pages/Help'

function App() {
  return (
    <Router>
      <Routes>
        <Route path="/" element={<Dashboard />} />
        <Route path="/scenarios" element={<Scenarios />} />
        <Route path="/help" element={<Help />} />
      </Routes>
    </Router>
  )
}

export default App

