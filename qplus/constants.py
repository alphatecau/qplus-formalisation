"""Model constants (Q+ Working Model v1.0)."""

import math

SEED = 20261218
N_PARTITIONS = 12
N_RADII = 6
N_STATES = 72
N_COIN = 3
DIM = N_STATES * N_COIN  # 216
START_POS = 30           # state 31 (radius 3, partition 7), 0-based index
ORIGIN_STATE = START_POS + 1   # 0_O: origin state (canonical initial state, state 31)

PHI = (1.0 + math.sqrt(5.0)) / 2.0
T_GRAND_CYCLE = 72 * 96 + 24        # 6936 model steps (adopted definition)
LAMBDA_CUTOFF = 10.0                # finite replacement for the diagram's infinity entry
PSI_C = 1.0 / math.sqrt(3.0)        # Re psi at origin of canonical initial state
THETA_MAX = 0.5                     # sector-coupling strength (radians)
PHI_PRIME = math.pi / 3.0           # prime phase (radians)
ETA = 0.25                          # consequence relaxation rate


