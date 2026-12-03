# FluidState.msg — Pneumatic (BR) or Vacuum (TR) circuit state.
# Topic: /<r>/fluid_state
# All pressures are explicitly labeled absolute or differential in Pascals [Pa].

std_msgs/Header header
uint64 epoch
string robot_id
string circuit_id               # e.g., "br_jaw_pneumatic" or "tr_vacuum_cup_head"
string component_id             # e.g., "jaw_cyl_left", "cup_array_4x38"
string profile_id
uint8 evidence_tier
uint32 validity_mask

uint32 VALID_SUPPLY_ABS = 1
uint32 VALID_CHAMBER_A_ABS = 2
uint32 VALID_CHAMBER_B_ABS = 4
uint32 VALID_AMBIENT_ABS = 8
uint32 VALID_VACUUM_DIFF = 16
uint32 VALID_MASS_FLOW = 32
uint32 VALID_INFERRED_FORCE = 64

bool is_vacuum_circuit          # True for TR vacuum; false for BR compressed air
float64 supply_absolute_pa      # [Pa] absolute
float64 chamber_a_absolute_pa   # [Pa] absolute
float64 chamber_b_absolute_pa   # [Pa] absolute
float64 ambient_absolute_pa     # [Pa] absolute (e.g., 101325.0)
float64 vacuum_differential_pa  # [Pa] (ambient - cup), >= 0 when pulling vacuum
float64 mass_flow_kg_s          # [kg/s]
float64 inferred_force_n        # [N] derived force from effective area
bool seal_detected
bool leak_fault
