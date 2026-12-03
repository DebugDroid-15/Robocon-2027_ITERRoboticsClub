MUSTIKA H7 LOCAL ROBOT CONTROLLER — P0 REPRESENTATION ONLY

Use one copy on BR-27 and another on TR-27. Do not connect the two boards together during competition. This is an editable presentation schematic, mechanical layout and partial copper route; it is NOT ready to fabricate, energize or install.

Mechanical: 65 x 56 mm Pi-format PCB, four nominal 2.7 mm non-plated holes on 58 x 49 mm centers, 40-pin socket on underside. Pin 1 location and row orientation were checked. This is not a certified HAT+; no ID EEPROM is fitted. Confirm Pi model, cooler, standoffs and cable clearances before revision.

Control: STM32H743VIT6, local 3.3 V regulator, 3.3 V UART to the Pi, TCAN332DR local classic-CAN interface, four PWM/direction command outputs, four encoder A/B pairs, lift/wrist step/direction, tool request, home/stop/start/freeze status and SWD. Pi GPIO UART must be configured for the actual Pi and OS. Internal clock is assumed; no firmware supplied.

BR role: issue local external-drive references and lift/wrist/jaw commands; condition home, start and permitted freeze inputs. TR role: use the same drive headers for the mecanum base and adapt tool request to the external vacuum controller. A local receiver or contactor is not part of this PCB. Confirm voltage, polarity, signal formats and driver-specific adapters before connecting anything. Analog-input industrial drives or 5/12/24 V sensors cannot be connected directly to the 3.3 V GPIOs.

Power: regulated Pi-header 5 V feeds AP2112K-3.3; do not feed traction/battery power through the header. At an illustrative 150 mA load, LDO loss = (5.0 - 3.3) V x 0.150 A = 0.255 W. Confirm real peak load, dropout and thermal rise. STOP_OK is monitor-only; external hardwired emergency isolation and gravity-load retention are required. CAN is local and nonisolated, rated device class 1 Mbit/s. Fit the 120-ohm termination jumper only at a physical bus end.

Checks: 40 footprints, two filled GND zones; critical UART, CAN, VCAP, quadrature and drive nets examined in KiCad-exported XML. Native PCB connectivity reported 25 unconnected items. Full ERC/DRC did not complete within the attempted time budgets; do not infer a clean check. No powered tests, firmware or final fabrication outputs are included.
