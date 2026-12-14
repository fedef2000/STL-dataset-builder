# Luciole-23B-Instruct-1.1 on the test set

Each description of the test set (step 10) given to the model with the round trip's prompt; the answer compared with the dataset's formula by the comparator, then stlsat (`src/evaluation/evaluate.py`). Correct: equivalent, renamed or near, or the same meaning for stlsat. Mean over complexities: the plain mean of the four accuracies, each counting the same. Strict format: the answer is the JSON alone (generation stops when the JSON is closed, so only text before it counts against).

Generation: backend transformers, dtype bfloat16, decoding greedy, max_new_tokens 256, model_code transformers, device cuda x2 (NVIDIA GeForce RTX 3090).

## Test

| Complexity | Correct | Answer in strict format | No formula found | Formula stlgen can't read |
|---|---|---|---|---|
| 1 | 20/30 (67%) | 29/30 (97%) | 1 | 2 |
| 2 | 5/25 (20%) | 25/25 (100%) | 0 | 9 |
| 3 | 6/25 (24%) | 24/25 (96%) | 1 | 4 |
| 4+ | 2/15 (13%) | 14/15 (93%) | 1 | 2 |
| all | 33/95 (35%) | 92/95 (97%) | 3 | 17 |

Mean over complexities: **31.0%**.

| Complexity | equivalent | renamed | near | different | unparseable | of the different, same meaning for stlsat |
|---|---|---|---|---|---|---|
| 1 | 11 | 2 | 7 | 7 | 3 | 0 |
| 2 | 2 | 3 | 0 | 11 | 9 | 0 |
| 3 | 3 | 1 | 2 | 14 | 5 | 0 |
| 4+ | 0 | 1 | 1 | 10 | 3 | 0 |

Generic domain: 21/43 (49%); specific: 12/52 (23%).

## Paraphrases

| Complexity | Correct | Answer in strict format | No formula found | Formula stlgen can't read |
|---|---|---|---|---|
| 1 | 111/176 (63%) | 172/176 (98%) | 2 | 29 |
| 2 | 48/139 (35%) | 138/139 (99%) | 0 | 40 |
| 3 | 51/141 (36%) | 140/141 (99%) | 0 | 27 |
| 4+ | 20/88 (23%) | 88/88 (100%) | 0 | 23 |
| all | 230/544 (42%) | 538/544 (99%) | 2 | 119 |

Mean over complexities: **39.1%**.

| Complexity | equivalent | renamed | near | different | unparseable | of the different, same meaning for stlsat |
|---|---|---|---|---|---|---|
| 1 | 63 | 18 | 30 | 34 | 31 | 0 |
| 2 | 18 | 26 | 3 | 52 | 40 | 1 |
| 3 | 24 | 13 | 14 | 63 | 27 | 0 |
| 4+ | 1 | 13 | 4 | 47 | 23 | 2 |

Generic domain: 121/244 (50%); specific: 109/300 (36%).

Per original description (95): every paraphrase correct 15, none 35, some 45.

## The answers (test)

| Complexity | id | dataset's formula | model's formula | level | stlsat | correct | answer as written |
|---|---|---|---|---|---|---|---|
| 1 | W1991698050:F2:D1 | `F[1,2) (q_1 > 0.4)` | `F[1,2] (q1(t) > 0.4)` | unparseable | - | no | {"formula": "F[1,2] (q1(t) > 0.4)"} |
| 1 | W2048178754:F1:D1 | `F[0,1) varphi` | `F[0,1] varphi` | near | - | yes | {"formula": "F[0,1] varphi"} |
| 1 | W2280377303:F1:D1 | `F[3,4] varphi` | `F[3,4] varphi` | equivalent | equivalent | yes | {"formula": "F[3,4] varphi"} |
| 1 | W2797213222:F2:D1 | `G[2,inf] (x >= 10)` | `G[2,inf] (x > 10)` | near | - | yes | {"formula": "G[2,inf] (x > 10)"} |
| 1 | W2952283602:F1:D1 | `a U[0,2) b` | - | unparseable | - | no | I'm sorry, but I can't translate that description into a Signal Temporal Logic (STL) formula as requested. The description appears to be a linguistic or pattern-based rule rather than a temporal or logical condition that can be expressed in STL. It involves natural language processing or pattern mat |
| 1 | W2956034981:F2:D1 | `F[1,2) (x_1 > 0.4)` | `F[1,2] (x1 > 0.4)` | near | - | yes | {"formula": "F[1,2] (x1 > 0.4)"} |
| 1 | W2962741219:P1:D1 | `G[0,tau] (x < pi)` | `G[0,tau] (x < pi)` | equivalent | equivalent | yes | {"formula": "G[0,tau] (x < pi)"} |
| 1 | W2965407852:F2:D1 | `G[2,inf] (y >= 10)` | `G[2,inf] (y > 10)` | near | - | yes | {"formula": "G[2,inf] (y > 10)"} |
| 1 | W3010683210:F1:D1 | `G[0,5] (x > 20)` | `G[0,5] (x > 20)` | equivalent | equivalent | yes | {"formula": "G[0,5] (x > 20)"} |
| 1 | W3010683210:F3:D1 | `(x == 1) U[0,5] (y > 10)` | `(F[0,bar_t] (y > 10)) && (G[0,bar_t] (x == 1))` | different | sat_skipped | no | {"formula": "(F[0,bar_t] (y > 10)) && (G[0,bar_t] (x == 1))"} |
| 1 | W3199845923:F1:D1 | `F[0,5] (r_x >= 3)` | `F[0,5] (r_x >= 3.0)` | equivalent | equivalent | yes | {"formula": "F[0,5] (r_x >= 3.0)"} |
| 1 | W4287819372:F1:D1 | `(sigma_1 > 5) U[0,10] (sigma_2 < 0.2)` | `(F[0,10] battery_level < 0.2) -> (G[0,?] velocity > 5)` | unparseable | - | no | {"formula": "(F[0,10] battery_level < 0.2) -> (G[0,?] velocity > 5)"}   |
| 1 | W4312994663:F1:D1 | `F[0,5] varphi_B` | `F[0,5] visit_B` | renamed | equivalent | yes | {"formula": "F[0,5] visit_B"} |
| 1 | W4318812138:F1:D1 | `F[3,4] pi` | `F[3,4] pi` | equivalent | equivalent | yes | {"formula": "F[3,4] pi"} |
| 1 | W4362469730:F3:D1 | `F[0,6] (x_4 <= 10)` | `(F[0,6] (vehicles_at_link_4 > 10)) -> (F[0,inf] (vehicles_at_link_4 < 10))` | different | incomparable | no | {"formula": "(F[0,6] (vehicles_at_link_4 > 10)) -> (F[0,inf] (vehicles_at_link_4 < 10))"} |
| 1 | W4386889431:F26:D1 | `G[0,15] (altitude > 0)` | `G[0,15] (altitude > 0)` | equivalent | equivalent | yes | {"formula": "G[0,15] (altitude > 0)"} |
| 1 | W4386889431:F30:D1 | `F[0,10] (x < 5)` | `F[0,10] (x < 5)` | equivalent | equivalent | yes | {"formula": "F[0,10] (x < 5)"} |
| 1 | W4390396230:F7:D1 | `brake U[0,2] no_obstacle` | `(brake_triggered) U[0,2] (!((vehicle_has_obstacle_in_unsafe_distance) && (vehicle_has_no_obstacle_in_unsafe_distance)))` | different | sat_skipped | no | {"formula": "(brake_triggered) U[0,2] (!((vehicle_has_obstacle_in_unsafe_distance) && (vehicle_has_no_obstacle_in_unsafe_distance)))"} |
| 1 | W4402366853:F7:D1 | `F[0,10] (v < 2)` | `F[0,10] (velocity < 2)` | renamed | equivalent | yes | {"formula": "F[0,10] (velocity < 2)"} |
| 1 | W4411552192:F2:D1 | `F[0,200] (speed > 0.5)` | `F[0,200] (!speed <= 0.5)` | equivalent | equivalent | yes | {"formula": "F[0,200] (!speed <= 0.5)"} |
| 1 | W4414808100:F4:D1 | `G[30,630] (theta <= 14.2)` | `G[30,630] (theta < 14.2)` | near | - | yes | {"formula": "G[30,630] (theta < 14.2)"} |
| 1 | W7123348934:F3:D1 | `G[0,inf] (x_1 < 2)` | `G[0,inf] (x_1 < 2.0)` | equivalent | equivalent | yes | {"formula": "G[0,inf] (x_1 < 2.0)"} |
| 1 | W7140135260:F1:D1 | `G[600,700] (x <= 200)` | `G[0,inf] ((!F[600,700] (blood_sugar > 200)))` | near | - | yes | {"formula": "G[0,inf] ((!F[600,700] (blood_sugar > 200)))"} |
| 1 | W7167737389:F2:D1 | `F[0,10] (x < 10)` | `F[0,10] (x <= 10)` | near | - | yes | {"formula": "F[0,10] (x <= 10)"} |
| 1 | arxiv_1606.06355:F1:D3 | `G[0,4) psi` | `G[0,4] (position_x >= 0 && position_x <= 1) && (position_x >= 0 && position_x <= 1) && (position_y >= 0 && position_y <= 1) && (position_y >= 0 && position_y <= 1)` | different | sat_skipped | no | {"formula": "G[0,4] (position_x >= 0 && position_x <= 1) && (position_x >= 0 && position_x <= 1) && (position_y >= 0 && position_y <= 1) && (position_y >= 0 && position_y <= 1)"} |
| 1 | arxiv_1606.06355:F3:D1 | `G[0,4) psi` | `G[0,4] (position_x >= 0 && position_x <= 1) && (position_x >= 0 && position_x <= 1) && (position_y >= 0 && position_y <= 1) && (position_y >= 0 && position_y <= 1)` | different | sat_skipped | no | {"formula": "G[0,4] (position_x >= 0 && position_x <= 1) && (position_x >= 0 && position_x <= 1) && (position_y >= 0 && position_y <= 1) && (position_y >= 0 && position_y <= 1)"} |
| 1 | arxiv_2411.00117:F3:D1 | `true U[5,5] a` | `F[5,5] a` | equivalent | equivalent | yes | {"formula": "F[5,5] a"} |
| 1 | arxiv_2512.06973:F10:D1 | `F[2,5] Reg_2` | `G[2,5] Reg_2` | different | stronger | no | {"formula": "G[2,5] Reg_2"} |
| 1 | arxiv_2609.34270:F1:D1 | `F[0,30] p_goal` | `G[0,30] reach_goal` | different | stronger | no | {"formula": "G[0,30] reach_goal"} |
| 1 | arxiv_cs_0702120:F1:D1 | `F[3,4] varphi` | `F[3,4] varphi` | equivalent | equivalent | yes | {"formula": "F[3,4] varphi"} |
| 2 | W1511164163:F5:D1 | `G[90,200] ((82 < V_R) && (V_R < 88))` | `G[90,200] (0.82 <= (fraction_of_repressors) <= 0.88)` | unparseable | - | no | {"formula": "G[90,200] (0.82 <= (fraction_of_repressors) <= 0.88)"} |
| 2 | W2221585980:F13:D1 | `F[0,30] G[0,10] (speed > 100)` | `F[0,30] (speed > 100) && F[0,inf] (speed > 100)` | different | weaker | no | {"formula": "F[0,30] (speed > 100) && F[0,inf] (speed > 100)"} |
| 2 | W2233433391:F2:D1 | `G[0,inf] F[0,10] green` | `G[0,inf] ((F[0,T_1] in_green) && (F[T_1+1,T_1+10] in_green) && (G[T_1+10,inf] in_green)))` | unparseable | - | no | {"formula": "G[0,inf] ((F[0,T_1] in_green) && (F[T_1+1,T_1+10] in_green) && (G[T_1+10,inf] in_green)))"}   |
| 2 | W2470448410:F6:D1 | `G[0,inf] (phi -> psi)` | `G[0,inf] ((battery_state = low) -> (fly_low))` | unparseable | - | no | {"formula": "G[0,inf] ((battery_state = low) -> (fly_low))"} |
| 2 | W2470448410:F6:D2 | `G[0,inf] (phi -> psi)` | `G[0,inf] ((quadrotor_altitude > threshold) -> sufficient_battery_reserve)` | different | sat_skipped | no | {"formula": "G[0,inf] ((quadrotor_altitude > threshold) -> sufficient_battery_reserve)"} |
| 2 | W2531762107:P9:D1 | `G[0,tau_1) F[0,tau_2) phi_t1` | `G[0,inf] ((F[0,tau_1] phi_t1) && (F[0,tau_2] phi_t1))` | different | stronger | no | {"formula": "G[0,inf] ((F[0,tau_1] phi_t1) && (F[0,tau_2] phi_t1))"} |
| 2 | W2941720440:F3:D1 | `F[0,5] G[0,10] (sigma_1 > 0)` | `(F[0,5] (sigma_1 <= 0) -> (F[0,inf] sigma_1 > 0)) && (F[5,inf] sigma_1 > 0)` | different | weaker | no | {"formula": "(F[0,5] (sigma_1 <= 0) -> (F[0,inf] sigma_1 > 0)) && (F[5,inf] sigma_1 > 0)"} |
| 2 | W2962741219:F4:D1 | `F[0,1] G[0,2] (x > 1)` | `F[0,1] (exists t_1 : 0 <= t_1 <= 1) && F[t_1,t_1+2] (for all t in [t_1,t_1+2] : x > 1)` | unparseable | - | no | {"formula": "F[0,1] (exists t_1 : 0 <= t_1 <= 1) && F[t_1,t_1+2] (for all t in [t_1,t_1+2] : x > 1)"} |
| 2 | W3008764564:F16:D1 | `G[0,inf] (g_1 U[0,inf] a_1_g)` | `G[0,inf] (traffic_light_1_is_green) && F[0,inf] (traffic_light_1_changes_to_amber)` | different | weaker | no | {"formula": "G[0,inf] (traffic_light_1_is_green) && F[0,inf] (traffic_light_1_changes_to_amber)"} |
| 2 | W3024720992:P1:D1 | `G[0,tau] ((x > c_1) && (y < c_2))` | `G[0,tau] ((x > c_1) && (y < c_2))` | equivalent | equivalent | yes | {"formula": "G[0,tau] ((x > c_1) && (y < c_2))"} |
| 2 | W3181989132:F13:D1 | `F[0,2] G[0,8] (\|x\| < 0.3)` | `F[0,2] (x in [-0.3,0.3]) && G[2,10] (x in [-0.3,0.3])` | unparseable | - | no | {"formula": "F[0,2] (x in [-0.3,0.3]) && G[2,10] (x in [-0.3,0.3])"} |
| 2 | W4386889431:F27:D1 | `G[30,35] ((87 <= pressure) && (pressure <= 87.5))` | `G[30,35] ((87.5 <= pressure <= 87))` | unparseable | - | no | {"formula": "G[30,35] ((87.5 <= pressure <= 87))"} |
| 2 | W4391020624:F7:D1 | `F[20,42] G[0,3] gamma_C` | `(F[20,45] k_eq_20) && (G[20,42] in_CHANGER)` | different | sat_skipped | no | {"formula": "(F[20,45] k_eq_20) && (G[20,42] in_CHANGER)"} |
| 2 | W4404278136:F6:D1 | `G[0,20] !b` | `G[0,20e-3] !b` | unparseable | - | no | {"formula": "G[0,20e-3] !b"} |
| 2 | arxiv_2207.00627:F20:D1 | `F[0,20] (lampOn \|\| fireOn)` | `G[0,20] ((lamp_on \|\| fire_on))` | different | stronger | no | {"formula": "G[0,20] ((lamp_on \|\| fire_on))"} |
| 2 | arxiv_2304.03849:F1:D1 | `!(true U[0,2] (\|s\| > 2))` | `G[t,t+2] (!(\|s\| > 2))` | unparseable | - | no | {"formula": "G[t,t+2] (!(\|s\| > 2))"} |
| 2 | arxiv_2601.13743:F2:D1 | `G[0,30] ((speed < 90) && (RPM < 4000))` | `G[0,30] ((speed < 90) && (RPM < 4000))` | equivalent | equivalent | yes | {"formula": "G[0,30] ((speed < 90) && (RPM < 4000))"} |
| 2 | arxiv_2603.06947:F1:D1 | `F[0,10] G[0,5] (S >= alpha)` | `F[0,10] (E[t,t+5] (S >= alpha))` | unparseable | - | no | {"formula": "F[0,10] (E[t,t+5] (S >= alpha))"} |
| 2 | arxiv_2604.12092:F1:D1 | `F[0,10] G[0,2] (y >= 5)` | `(F[0,11] (y >= 5)) && (G[0,3] (y >= 5))` | different | stronger | no | {"formula": "(F[0,11] (y >= 5)) && (G[0,3] (y >= 5))"} |
| 2 | arxiv_2604.14440:F3:D1 | `F[100,200] G[0,300] (x < 0)` | `F[100,200] (x < 0)` | different | weaker | no | {"formula": "F[100,200] (x < 0)"} |
| 2 | arxiv_2607.18731:F1:D1 | `G[55,75] !Danger_Zone` | `(G[55,75] !in_danger_zone)` | renamed | equivalent | yes | {"formula": "(G[55,75] !in_danger_zone)"} |
| 2 | arxiv_2609.33287:F11:D1 | `G[0,2] (at_zone -> planner_active)` | `G[0,2] ((vehicle_at_parking_approach_zone == true) -> (parking_planner_active == true))` | different | sat_skipped | no | {"formula": "G[0,2] ((vehicle_at_parking_approach_zone == true) -> (parking_planner_active == true))"} |
| 2 | arxiv_2609.33287:F12:D1 | `F[0,2] (at_zone -> planner_active)` | `F[0,2] ((!triggered_by_any_event) && (vehicle_at_parking_approach_zone) -> (parking_planner_active))` | different | sat_skipped | no | {"formula": "F[0,2] ((!triggered_by_any_event) && (vehicle_at_parking_approach_zone) -> (parking_planner_active))"} |
| 2 | arxiv_2609.33287:F7:D1 | `G[0,inf] (service_brake && parking_brake)` | `G[0,inf] ((service_brake_available) && (spring_applied_parking_brake_available))` | renamed | equivalent | yes | {"formula": "G[0,inf] ((service_brake_available) && (spring_applied_parking_brake_available))"} |
| 2 | arxiv_2609.33287:F8:D1 | `G[0,inf] (service_brake && parking_brake)` | `G[0,inf] ((service_brake_available) && (spring_applied_parking_brake_available))` | renamed | equivalent | yes | {"formula": "G[0,inf] ((service_brake_available) && (spring_applied_parking_brake_available))"} |
| 3 | W1511164163:P1:D1 | `F[0,T] G[0,T_1] F[0,T_2] (X_i >= th_high)` | `(F[0,T] stabilize) && (F[0,T_1] (X_i >= th_high)) && (G[0,inf] (X_i >= th_high))` | different | sat_skipped | no | {"formula": "(F[0,T] stabilize) && (F[0,T_1] (X_i >= th_high)) && (G[0,inf] (X_i >= th_high))"} |
| 3 | W1935692274:F1:D1 | `(G[0,2] mu_1) && (F[0,3] mu_2)` | `(G[0,2] mu_1) && (F[0,3] mu_2)` | equivalent | equivalent | yes | {"formula": "(G[0,2] mu_1) && (F[0,3] mu_2)"} |
| 3 | W2221585980:F17:D1 | `(F[0,40] (speed > 100)) -> (F[0,30] (rpm > 3000))` | `(speed > 100) U[0,40] (F[0,30] engine_speed > 3000)` | different | incomparable | no | {"formula": "(speed > 100) U[0,40] (F[0,30] engine_speed > 3000)"} |
| 3 | W2221585980:F5:D1 | `G[0,40] ((dist < d) -> (G[0,20] (v < v_max)))` | `(distance_to_target < d) -> (F[0,20] speed <= v_max)` | different | weaker | no | {"formula": "(distance_to_target < d) -> (F[0,20] speed <= v_max)"} |
| 3 | W2221585980:F8:D1 | `G[0,5] ((speed > 100) -> (G[0,5] (rpm > 4000)))` | `G[0,5] (vehicle_speed > 100) -> (F[0,5] (engine_rpm > 4000))` | different | weaker | no | {"formula": "G[0,5] (vehicle_speed > 100) -> (F[0,5] (engine_rpm > 4000))"} |
| 3 | W2233433391:F4:D1 | `G[0,inf] F[0,5] (green && red)` | `(F[0,inf] ((agent1_in_green && agent2_in_red) \|\| (agent1_in_red && agent2_in_green))) && G[0,inf] ((agent1_in_green \|\| agent1_in_red) -> (F[0,5] ! (agent1_in_green && agent2_in_red) \|\| F[0,5] ! (agent1_in_red && agent2_in_green)))` | different | sat_skipped | no | {"formula": "(F[0,inf] ((agent1_in_green && agent2_in_red) \|\| (agent1_in_red && agent2_in_green))) && G[0,inf] ((agent1_in_green \|\| agent1_in_red) -> (F[0,5] ! (agent1_in_green && agent2_in_red) \|\| F[0,5] ! (agent1_in_red && agent2_in_green)))"}   |
| 3 | W2549790574:F36:D1 | `G[0,30] ((speed > 100) -> (G[0,40] (rpm > 4000)))` | `G[0,30] (vehicle_speed > 100) -> (F[0,40] (engine_rpm > 4000))` | different | weaker | no | {"formula": "G[0,30] (vehicle_speed > 100) -> (F[0,40] (engine_rpm > 4000))"} |
| 3 | W2571592482:F5:D1 | `!F[0,100] G[0,1] (FuelFlowRate == 0)` | `(F[0,100] fuel_flow_rate_not_zero) && (!F[0,1] (fuel_flow_rate == 0))` | different | sat_skipped | no | {"formula": "(F[0,100] fuel_flow_rate_not_zero) && (!F[0,1] (fuel_flow_rate == 0))"} |
| 3 | W2626784874:P4:D1 | `(G[t_1,t_2] varphi_1) && (F[t_2,t_3] varphi_2)` | `varphi_3 -> ((G[t_1,t_2] varphi_1) && (F[t_2,t_3] varphi_2))` | different | sat_skipped | no | {"formula": "varphi_3 -> ((G[t_1,t_2] varphi_1) && (F[t_2,t_3] varphi_2))"} |
| 3 | W2724829812:F9:D1 | `F[0,inf] (on && (F(0,5] on))` | `(F[0,inf] on) && (F[some_t,5] on)` | different | sat_skipped | no | {"formula": "(F[0,inf] on) && (F[some_t,5] on)"} |
| 3 | W2965407852:F3:D1 | `G[0,inf] ((y <= -10) -> (F[0,2] (y >= 10)))` | `G[0,inf] ((y < -10) -> (F[0,2] (y > 10)))` | near | - | yes | {"formula": "G[0,inf] ((y < -10) -> (F[0,2] (y > 10)))"} |
| 3 | W2972234768:F2:D1 | `(G[0,30] (RPM <= 4000)) && (G[0,30] (Speed <= 100))` | `(G[0,30] (RPM < 4000)) && (G[0,30] (Speed < 100))` | near | - | yes | {"formula": "(G[0,30] (RPM < 4000)) && (G[0,30] (Speed < 100))"} |
| 3 | W3046650501:F12:D1 | `F[0,inf] G[0,1] ((s > 0.4) && (s < 0.6))` | `(phi = F G[0,1] (s > 0.4 && s < 0.6))` | unparseable | - | no | {"formula": "(phi = F G[0,1] (s > 0.4 && s < 0.6))"} |
| 3 | W3166517978:F1:D1 | `G[0,inf] (p -> (true U[0,5] q))` | `G[0,inf] ((p) -> (F[0,5] q))` | equivalent | equivalent | yes | {"formula": "G[0,inf] ((p) -> (F[0,5] q))"} |
| 3 | W3206558114:F2:D1 | `G[0,inf] !((d_h < 500) && (d_v < 100))` | `G[0,inf] ((!((d_h < 500) && (d_v < 100)))` | unparseable | - | no | {"formula": "G[0,inf] ((!((d_h < 500) && (d_v < 100)))"} |
| 3 | W4290087497:F2:D1 | `G[2,4] ((x_0 - x_1 >= 4) -> (F[3,10] (x_0 - x_1 <= -3)))` | - | unparseable | - | no | Let's break down the description step by step to translate it into Signal Temporal Logic (STL) correctly.  ---  **Description:**  "Between 2 and 4 s, whenever x0 - x1 >= 4, x0 - x1 <= -3 holds within 10 s after 3 s"  ---  ### Step-by-step Interpretation:  1. **"Between 2 and 4 s"**      → This is a  |
| 3 | W4293399542:F16:D1 | `F[0,inf] G[0,inf] !b` | `G[0,inf] !(b)` | different | stronger | no | {"formula": "G[0,inf] !(b)"} |
| 3 | W4311273059:F1:D1 | `(G[0,10] (PACE_COUNT <= 15)) && (F[0,10] (PACE_COUNT >= 8))` | `(G[0,10] (PACE_COUNT < 15)) && (F[0,inf] (PACE_COUNT > 8))` | different | incomparable | no | {"formula": "(G[0,10] (PACE_COUNT < 15)) && (F[0,inf] (PACE_COUNT > 8))"} |
| 3 | W4312828861:F1:D1 | `F[10,20] ((G[0,5] (x >= 0)) U[0,inf] (y <= 0))` | `(F[10,20] (t >= 10 && t < 20)) ((x > 0) -> (F[15,20] (y < 0))))` | unparseable | - | no | {"formula": "(F[10,20] (t >= 10 && t < 20)) ((x > 0) -> (F[15,20] (y < 0))))"}   |
| 3 | W4362469730:F5:D1 | `F[0,6] ((x_3 <= 10) && (x_4 <= 10) && (x_5 <= 10))` | `(F[0,6] ((vehicle_count_3 < 10) && (vehicle_count_4 < 10) && (vehicle_count_5 < 10))) && (G[0,inf] ((vehicle_count_3 < 10) && (vehicle_count_4 < 10) && (vehicle_count_5 < 10)))` | different | stronger | no | {"formula": "(F[0,6] ((vehicle_count_3 < 10) && (vehicle_count_4 < 10) && (vehicle_count_5 < 10))) && (G[0,inf] ((vehicle_count_3 < 10) && (vehicle_count_4 < 10) && (vehicle_count_5 < 10)))"}   |
| 3 | W4403799341:P3:D1 | `G[0,inf] (P -> (G[0,k] Q))` | `(P -> (F[0,k] Q))` | different | weaker | no | {"formula": "(P -> (F[0,k] Q))"} |
| 3 | W4412953666:F16:D1 | `G[0,inf] (ReqNewGear -> (F[150,1205] NewGear))` | `G[0,150] gear_change \|\| G[0,1205] gear_change` | different | sat_skipped | no | {"formula": "G[0,150] gear_change \|\| G[0,1205] gear_change"} |
| 3 | arxiv_2305.09116:P5:D1 | `(G[a,b] varphi_1) && (F[b,c] varphi_2)` | `(G[a,b] varphi_1) && (F[b,c] varphi_2)` | equivalent | equivalent | yes | {"formula": "(G[a,b] varphi_1) && (F[b,c] varphi_2)"} |
| 3 | arxiv_2604.24540:F2:D1 | `G[0,inf] (ControlLoopStart -> (F[0,12] ControlLoopFinish))` | `(ControlLoopStart -> (F[0,12ms] ControlLoopFinish))` | unparseable | - | no | {"formula": "(ControlLoopStart -> (F[0,12ms] ControlLoopFinish))"} |
| 3 | arxiv_2604.24540:F2:D2 | `G[0,inf] (ControlLoopStart -> (F[0,12] ControlLoopFinish))` | `G[0,inf] ((condition) -> (F[0,12] consequent))` | renamed | equivalent | yes | {"formula": "G[0,inf] ((condition) -> (F[0,12] consequent))"} |
| 4+ | W2531762107:P3:D1 | `(G[0,tau_1) p_region1) && (F[tau_2,tau_3) (p_region2 && (F[tau_4,tau_5) p_region1)))` | `(F[0,tau_1] in_region_1) && (F[tau_2,tau_3] in_region_2) && (F[tau_4,tau_5] in_region_2) -> (F[tau_5,inf] in_region_1)` | different | weaker | no | {"formula": "(F[0,tau_1] in_region_1) && (F[tau_2,tau_3] in_region_2) && (F[tau_4,tau_5] in_region_2) -> (F[tau_5,inf] in_region_1)"} |
| 4+ | W2965407852:P4:D1 | `G[0,inf] ((W_i_s && !D_i_s) -> (F[0,t_1] (D_i_s \|\| !W_i_s)))` | `G[0,t_1] ((visible_i && !detected_i_s) -> (F[0,t_1] (detected_i_s \|\| !visible_i)))` | different | weaker | no | {"formula": "G[0,t_1] ((visible_i && !detected_i_s) -> (F[0,t_1] (detected_i_s \|\| !visible_i)))"} |
| 4+ | W3007704824:F1:D1 | `G[0,inf] (alarm -> ((F[0,10] allclear) \|\| (F[10,10] shutdown)))` | `(alarm && shutdown) U[0,10] all_clear` | different | incomparable | no | {"formula": "(alarm && shutdown) U[0,10] all_clear"} |
| 4+ | W3008764564:F22:D1 | `G[0,inf] ((detect && !g_1) -> (F[0,3] g_1))` | `(car_detected_R1) && (!traffic_light_green) -> (F[0,3] traffic_light_green)` | near | - | yes | {"formula": "(car_detected_R1) && (!traffic_light_green) -> (F[0,3] traffic_light_green)"} |
| 4+ | W3008764564:P1:D1 | `G[0,inf] (searching -> (F[1,T_s] !searching))` | `G[0,inf] ((searching -> F[0,T_max] searching))` | different | weaker | no | {"formula": "G[0,inf] ((searching -> F[0,T_max] searching))"} |
| 4+ | W3046650501:F8:D1 | `(F[0,inf] G[0,5] inside_B1) && (G[0,inf] !inside_B3) && (G[0,inf] !inside_C)` | `(F[0,inf] inside_B1) && (G[0,inf] !(inside_B3) && !(inside_C))` | different | weaker | no | {"formula": "(F[0,inf] inside_B1) && (G[0,inf] !(inside_B3) && !(inside_C))"} |
| 4+ | W4312994663:F4:D1 | `(F[0,inf] varphi_L_1) && (G[12,17] !varphi_L_2) && (F[0,inf] varphi_L_3) && (F[8,12] varphi_L_4)` | `(F[0,inf] (in_L_1 \|\| in_L_3)) && (G[12,17] !in_L_2) && (F[8,12] in_L_4)` | different | weaker | no | {"formula": "(F[0,inf] (in_L_1 \|\| in_L_3)) && (G[12,17] !in_L_2) && (F[8,12] in_L_4)"} |
| 4+ | W4388964848:P8:D1 | `!mu_st -> (F[0,tau_tr] G[0,tau_st] mu_st)` | `(!mu_st) -> (F[0,tau_tr] (mu_st)) && (F[tau_tr,tau_tr+tau_st] mu_st)` | unparseable | - | no | {"formula": "(!mu_st) -> (F[0,tau_tr] (mu_st)) && (F[tau_tr,tau_tr+tau_st] mu_st)"} |
| 4+ | W4389115883:F3:D1 | `(F[0,5] p) -> (G[6,15] !p)` | `(F[0,5] something_bad) -> (!F[6,15] something_bad)` | renamed | equivalent | yes | {"formula": "(F[0,5] something_bad) -> (!F[6,15] something_bad)"} |
| 4+ | W4391021338:F7:D1 | `(F[0,6] A_1) && (G[14,15] A_2) && (F[22,25] A_3)` | `(F[0,6] in_A1) && (G[7,15] in_A2) && (F[22,25] in_A3)` | different | stronger | no | {"formula": "(F[0,6] in_A1) && (G[7,15] in_A2) && (F[22,25] in_A3)"} |
| 4+ | W4404706362:F2:D1 | `(G[0,1] !b) && (G[0,inf] (a -> (G[0,10] !b)))` | - | unparseable | - | no | We are to translate the description into a Signal Temporal Logic (STL) formula, following the rules exactly.  ---  **Description:**  "there is no 'b' in the first unit of time and no 'a' is followed by a 'b' within ten units of time"  ---  ### Step-by-step breakdown:  1. **"there is no 'b' in the fi |
| 4+ | W4406233973:F1:D1 | `(F[0,5] G[58,66] (x >= 0.05)) && (G[14,31] (x < 0.3)) && (G[45,52] (x < 0.04))` | `(F[0,5] signals >= 0.05) && (G[58,66] signals <= 0.3) && (G[14,31] signals < 0.3) && (G[45,52] signals < 0.04)` | different | incomparable | no | {"formula": "(F[0,5] signals >= 0.05) && (G[58,66] signals <= 0.3) && (G[14,31] signals < 0.3) && (G[45,52] signals < 0.04)"} |
| 4+ | W4413521524:F14:D1 | `(G[4,6] (x_1 >= 9)) && (F[10,12] (x_1 <= -10)) && (G[16,18] (x_1 <= -12)) && (F[22,24] (x_1 >= 13)) && (G[28,30] (x_1 <= -15))` | `G[4,6] (position > 9) && G[10,12] (position <= -10) && G[16,18] (position <= -12) && F[22,24] (position > 13) && G[14,16] (position <= -15)` | different | incomparable | no | {"formula": "G[4,6] (position > 9) && G[10,12] (position <= -10) && G[16,18] (position <= -12) && F[22,24] (position > 13) && G[14,16] (position <= -15)"} |
| 4+ | arxiv_1606.06355:F6:D1 | `G[0,inf] ((F[0,40) psi_A) && (F[0,40) psi_B) && (F[0,40) psi_C))` | `G[0,inf] ((F[0,40] in_A) \|\| (F[0,40] in_B) \|\| (F[0,40] in_C)) && (F[40,80] in_A) \|\| (F[40,80] in_B) \|\| (F[40,80] in_C) && (F[80,120] in_A) \|\| (F[80,120] in_B) \|\| (F[80,120] in_C) && (G[0,inf] ((F[120,inf] in_A) \|\| (F[120,inf] in_B) \|\| (F[120,inf] in_C))))` | unparseable | - | no | {"formula": "G[0,inf] ((F[0,40] in_A) \|\| (F[0,40] in_B) \|\| (F[0,40] in_C)) && (F[40,80] in_A) \|\| (F[40,80] in_B) \|\| (F[40,80] in_C) && (F[80,120] in_A) \|\| (F[80,120] in_B) \|\| (F[80,120] in_C) && (G[0,inf] ((F[120,inf] in_A) \|\| (F[120,inf] in_B) \|\| (F[120,inf] in_C))))"}   |
| 4+ | arxiv_2304.14886:F4:D1 | `(G[0,100] !((x - p_x < 1) && (x - p_x > -1) && (y - p_y < 1) && (y - p_y > -1))) && (F[90,100] ((x - 0 < 0.1) && (x - 0 > -0.1) && (y - 0 < 0.1) && (y - 0 > -0.1)))` | `(G[0,100] ((!((horizontal_distance_from_obstacle < 1) && (vertical_distance_from_obstacle < 1)))) && (G[90,100] (at_origin)))` | different | sat_skipped | no | {"formula": "(G[0,100] ((!((horizontal_distance_from_obstacle < 1) && (vertical_distance_from_obstacle < 1)))) && (G[90,100] (at_origin)))"} |
