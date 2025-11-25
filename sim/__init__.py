"""
Simulation module for IPMSM digital twin.
"""

from .ipmsm_model import SimpleIPMSM, IPMSMModel
from .sim_runner import SimRunner
from .gen_dataset import DatasetGenerator

__all__ = ['SimpleIPMSM', 'IPMSMModel', 'SimRunner', 'DatasetGenerator']

