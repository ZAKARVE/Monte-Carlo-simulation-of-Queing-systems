"""Tools for simulation and analysis of a stable M/M/1 queue."""

from .simulator import ReplicationResult, simulate_replication
from .theory import MM1Theory

__all__ = ["MM1Theory", "ReplicationResult", "simulate_replication"]
