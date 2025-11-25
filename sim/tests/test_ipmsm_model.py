"""
Tests for IPMSM model.
"""

import pytest
import numpy as np
from sim.ipmsm_model import SimpleIPMSM


def test_model_initialization():
    """Test model initialization."""
    model = SimpleIPMSM()
    assert model.id == 0.0
    assert model.iq == 0.0
    assert model.omega == 0.0
    assert model.theta == 0.0


def test_model_step():
    """Test model step function."""
    model = SimpleIPMSM()
    id, iq, Te, omega, theta = model.step(vd=1.0, vq=1.0, load_torque=0.0)
    
    assert isinstance(id, float)
    assert isinstance(iq, float)
    assert isinstance(Te, float)
    assert isinstance(omega, float)
    assert isinstance(theta, float)


def test_model_reset():
    """Test model reset."""
    model = SimpleIPMSM()
    model.step(vd=1.0, vq=1.0, load_torque=0.0)
    model.reset()
    
    assert model.id == 0.0
    assert model.iq == 0.0
    assert model.omega == 0.0
    assert model.theta == 0.0


def test_deterministic_output():
    """Test that model produces deterministic outputs."""
    model1 = SimpleIPMSM()
    model2 = SimpleIPMSM()
    
    # Run same sequence with fixed inputs
    np.random.seed(42)
    inputs1 = [np.random.uniform(-12, 12, 2) for _ in range(10)]
    
    np.random.seed(42)
    inputs2 = [np.random.uniform(-12, 12, 2) for _ in range(10)]
    
    for (vd1, vq1), (vd2, vq2) in zip(inputs1, inputs2):
        out1 = model1.step(vd1, vq1)
        out2 = model2.step(vd2, vq2)
        
        assert np.allclose(out1, out2)

