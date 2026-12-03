# MatchEvent.msg — Deterministic competition rule event record.
# Topic: /referee/events

std_msgs/Header header
uint64 epoch
uint64 sequence
string event_id
string team_id                  # "red" or "blue"
string robot_id                 # "br", "tr", or "none"
string object_id                # e.g., "earth_01", "sky_03", "mustika_red_01"
string zone_id                  # e.g., "transfer_area_red", "l2_central_pillar"
string rule_reference           # e.g., "Rulebook_V1.1_4.4.3"
uint8 evidence_tier

uint8 TRANSITION_NONE = 0
uint8 TRANSITION_OWNERSHIP_ACQUIRED = 1
uint8 TRANSITION_OWNERSHIP_RELEASED = 2
uint8 TRANSITION_ZONE_ENTRY = 3
uint8 TRANSITION_TOWER_LAYER_SCORED = 4
uint8 TRANSITION_SANCTUARY_LATCHED = 5
uint8 TRANSITION_MUSTIKA_DELIVERED = 6
uint8 TRANSITION_RETRY_TRIGGERED = 7
uint8 TRANSITION_RULE_VIOLATION = 8
uint8 TRANSITION_CUTOFF = 9

uint8 REASON_OK = 0
uint8 REASON_FLOOR_CONTACT_DISALLOWED = 1
uint8 REASON_BOUNDARY_VIOLATION = 2
uint8 REASON_UNRESOLVED_ROUTE_POLICY = 3
uint8 REASON_HELD_AT_CUTOFF = 4
uint8 REASON_WRONG_LAYER_ORDER = 5
uint8 REASON_CAPACITY_EXCEEDED = 6
uint8 REASON_PRECONDITION_NOT_MET = 7

uint8 transition
uint8 reason
int32 score_delta
geometry_msgs/Pose event_pose   # SI meters in arena_world frame
string[] contact_evidence_ids
string description
