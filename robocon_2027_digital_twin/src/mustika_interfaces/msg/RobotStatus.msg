# RobotStatus.msg — Independent per-robot status, safety, and mode telemetry.
# Topic: /<r>/status (r in {br, tr})

std_msgs/Header header
uint64 epoch
uint64 sequence
string robot_id                 # "br" or "tr"
string profile_id               # Parameter/fidelity profile identifier
uint8 evidence_tier             # Evidence tier enum (see constants)
uint32 validity_mask            # Bitmask indicating valid optional fields

# Evidence tier constants
uint8 TIER_SCRIPTED = 0
uint8 TIER_ANALYTICAL = 1
uint8 TIER_SIMULATED_PROVISIONAL = 2
uint8 TIER_SIMULATED_CALIBRATED = 3
uint8 TIER_BENCH_HIL = 4
uint8 TIER_PHYSICAL = 5

# Control mode constants
uint8 MODE_DISABLED = 0
uint8 MODE_TELEOP_TRAINING = 1
uint8 MODE_AUTONOMOUS_TRAINING = 2
uint8 MODE_AUTONOMOUS_COMPETITION = 3
uint8 MODE_REPLAY = 4

uint8 control_mode
uint8 mission_phase             # Robot-specific state machine phase enum
bool drive_ready
bool estop_latched
bool referee_frozen             # True only when referee freeze is active
uint32 interlock_mask           # Active safety interlocks (e.g., high-lift/climb)
uint32 fault_mask               # Latched fault bits
string observation_id           # Optional local perception observation ID
string status_note
