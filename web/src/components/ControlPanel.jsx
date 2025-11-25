import React, { useState, useEffect } from 'react';
import { Play, StopCircle } from 'lucide-react';
import { useWebSocket } from '../hooks/useWebSocket';

const pillStyle = (bg, text) => ({
  display: 'inline-flex',
  alignItems: 'center',
  padding: '4px 10px',
  borderRadius: '9999px',
  background: bg,
  color: text,
  fontSize: '11px',
  fontWeight: 500,
  gap: '6px',
});

const ControlPanel = () => {
  const [isRunning, setIsRunning] = useState(false);
  const [isLoading, setIsLoading] = useState(false);
  const { sendMessage, isConnected } = useWebSocket();

  const handleStart = async () => {
    if (isRunning) return;
    
    setIsLoading(true);
    try {
      const response = await fetch('http://localhost:8000/api/control/start', {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
        },
      });
      
      if (response.ok) {
        setIsRunning(true);
      }
    } catch (error) {
      console.error('Error starting control loop:', error);
    } finally {
      setIsLoading(false);
    }
  };

  const handleStop = async () => {
    if (!isRunning) return;
    
    setIsLoading(true);
    try {
      const response = await fetch('http://localhost:8000/api/control/stop', {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
        },
      });
      
      if (response.ok) {
        setIsRunning(false);
      }
    } catch (error) {
      console.error('Error stopping control loop:', error);
    } finally {
      setIsLoading(false);
    }
  };

  // Listen for status updates from WebSocket
  useEffect(() => {
    if (!sendMessage) return;
    
    const handleMessage = (event) => {
      const data = JSON.parse(event.data);
      if (data.type === 'status') {
        setIsRunning(data.running);
      }
    };
    
    // Add event listener for WebSocket messages
    const ws = sendMessage.connection;
    ws.addEventListener('message', handleMessage);
    
    return () => {
      ws.removeEventListener('message', handleMessage);
    };
  }, [sendMessage]);

  const startDisabled = isRunning || isLoading || !isConnected;
  const stopDisabled = !isRunning || isLoading || !isConnected;

  return (
    <div
      style={{
        background: 'rgba(15, 23, 42, 0.9)',
        borderRadius: '16px',
        border: '1px solid rgba(148, 163, 184, 0.35)',
        boxShadow: '0 20px 40px rgba(15, 23, 42, 0.7)',
        padding: '14px 18px',
        backdropFilter: 'blur(18px)',
      }}
    >
      <div
        style={{
          display: 'flex',
          alignItems: 'center',
          justifyContent: 'space-between',
          gap: '16px',
        }}
      >
        {/* Status pills */}
        <div style={{ display: 'flex', alignItems: 'center', gap: '10px', flexWrap: 'wrap' }}>
          <div style={pillStyle('rgba(15, 118, 110, 0.25)', '#6ee7b7')}>
            <span
              style={{
                width: 8,
                height: 8,
                borderRadius: '9999px',
                backgroundColor: isConnected ? '#22c55e' : '#ef4444',
              }}
            />
            <span>{isConnected ? 'WebSocket: Connected' : 'WebSocket: Disconnected'}</span>
          </div>

          <div style={pillStyle('rgba(59, 130, 246, 0.25)', '#bfdbfe')}>
            <span
              style={{
                width: 8,
                height: 8,
                borderRadius: '9999px',
                backgroundColor: isRunning ? '#22c55e' : '#eab308',
              }}
            />
            <span>{isRunning ? 'Control loop: Running' : 'Control loop: Stopped'}</span>
          </div>
        </div>

        {/* Start / Stop buttons */}
        <div style={{ display: 'flex', gap: '10px' }}>
          <button
            onClick={handleStart}
            disabled={startDisabled}
            style={{
              display: 'inline-flex',
              alignItems: 'center',
              justifyContent: 'center',
              padding: '8px 18px',
              borderRadius: '9999px',
              border: 'none',
              fontSize: '13px',
              fontWeight: 600,
              cursor: startDisabled ? 'not-allowed' : 'pointer',
              opacity: startDisabled ? 0.5 : 1,
              background: startDisabled
                ? 'rgba(31, 41, 55, 0.9)'
                : 'linear-gradient(135deg, #22c55e, #4ade80)',
              color: '#0b1120',
              boxShadow: startDisabled
                ? 'none'
                : '0 10px 30px rgba(34, 197, 94, 0.45)',
              transition: 'transform 120ms ease-out, box-shadow 120ms ease-out',
            }}
          >
            <Play size={16} style={{ marginRight: 6 }} />
            {isLoading && !isRunning ? 'Starting…' : 'Start'}
          </button>

          <button
            onClick={handleStop}
            disabled={stopDisabled}
            style={{
              display: 'inline-flex',
              alignItems: 'center',
              justifyContent: 'center',
              padding: '8px 18px',
              borderRadius: '9999px',
              border: '1px solid rgba(248, 113, 113, 0.6)',
              fontSize: '13px',
              fontWeight: 600,
              cursor: stopDisabled ? 'not-allowed' : 'pointer',
              opacity: stopDisabled ? 0.45 : 1,
              background: stopDisabled
                ? 'rgba(31, 41, 55, 0.9)'
                : 'linear-gradient(135deg, #f97373, #ef4444)',
              color: '#0b1120',
              boxShadow: stopDisabled
                ? 'none'
                : '0 10px 30px rgba(248, 113, 113, 0.45)',
              transition: 'transform 120ms ease-out, box-shadow 120ms ease-out',
            }}
          >
            <StopCircle size={16} style={{ marginRight: 6 }} />
            {isLoading && isRunning ? 'Stopping…' : 'Stop'}
          </button>
        </div>
      </div>
    </div>
  );
};

export default React.memo(ControlPanel);
