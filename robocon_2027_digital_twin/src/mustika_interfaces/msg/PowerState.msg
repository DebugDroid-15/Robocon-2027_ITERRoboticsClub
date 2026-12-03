# PowerState.msg — Electrical bus, power, energy, and thermal state.
# Topic: /<r>/power_state
# Sign convention: positive current_a indicates discharge from battery/bus.
# Missing/unresolved fields MUST set corresponding valid_* = false (never use 0 as sentinel).

std_msgs/Header header
uint64 epoch
string robot_id
string profile_id
uint8 evidence_tier
uint32 validity_mask

uint32 VALID_VOLTAGE = 1
uint32 VALID_CURRENT = 2
uint32 VALID_POWER = 4
uint32 VALID_ENERGY = 8
uint32 VALID_SOC = 16
uint32 VALID_TEMPERATURE = 32

float64 voltage_v               # Volts [V]
float64 current_a               # Amperes [A], + = discharge
float64 power_w                 # Watts [W]
float64 energy_j                # Integrated energy [J]
float64 soc_fraction            # State of charge [0.0, 1.0]
float64 temperature_k           # Kelvin [K]
float64 voltage_uncertainty_v   # Optional uncertainty [V]
