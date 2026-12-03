# MatchState.msg — Competition referee state (observer-only in competition mode).
# Topic: /referee/match_state

std_msgs/Header header
uint64 epoch
uint64 sequence
string rule_profile_hash        # SHA-256 or ID of active rule profile (e.g., V1.1)
uint8 evidence_tier

uint8 PHASE_PRE_MATCH = 0
uint8 PHASE_RUNNING = 1
uint8 PHASE_FROZEN = 2
uint8 PHASE_CUTOFF = 3
uint8 PHASE_ABORTED = 4

uint8 phase
builtin_interfaces/Duration elapsed_time
builtin_interfaces/Duration remaining_time
int32 red_score
int32 blue_score
bool sanctuary_mandate_red
bool sanctuary_mandate_blue
bool competition_eligible       # False if unresolved route policy (e.g. TR full ramp) is active
string eligibility_note
bool cutoff_active
