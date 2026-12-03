# TR-27 TF Frame Reference

```text
tr_base_link
└── tr_chassis_link
    ├── tr_front_left_wheel_link
    ├── tr_front_right_wheel_link
    ├── tr_rear_left_wheel_link
    ├── tr_rear_right_wheel_link
    └── tr_fixed_mast_link
        └── tr_mast_link
            └── tr_carriage_link
                └── tr_boom_link
                    └── tr_wrist_link
                        ├── tr_vacuum_plate_link
                        │   ├── tr_vacuum_cup_1_link
                        │   ├── tr_vacuum_cup_2_link
                        │   ├── tr_vacuum_cup_3_link
                        │   ├── tr_vacuum_cup_4_link
                        │   └── tr_bellows_cup_link
                        └── tr_ball_quill_link
```

All 17 links form a single connected tree rooted at `tr_base_link` with zero cycles or duplicate frame names.
