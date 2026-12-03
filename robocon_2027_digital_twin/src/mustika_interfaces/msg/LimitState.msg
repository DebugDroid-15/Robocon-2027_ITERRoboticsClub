# LimitState.msg — Joint end-stop / limit switch telemetry.
# Units: meters [m] for prismatic joints, radians [rad] for revolute joints.

std_msgs/Header header
uint64 epoch
string robot_id
string joint_id
uint8 evidence_tier
uint32 validity_mask

float64 measured_position       # [m] or [rad]
bool lower_limit_triggered
bool upper_limit_triggered
bool position_valid
bool debounced
