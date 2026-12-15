# Qwen3-30B-A3B-Instruct-2507 on the test set

Each description of the test set (step 10) given to the model with the round trip's prompt; the answer compared with the dataset's formula by the comparator, then stlsat (`src/evaluation/evaluate.py`). Correct: equivalent, renamed or near, or the same meaning for stlsat. Mean over complexities: the plain mean of the four accuracies, each counting the same. Strict format: the answer is the JSON alone (generation stops when the JSON is closed, so only text before it counts against).

Generation: backend transformers, dtype bfloat16, decoding greedy, max_new_tokens 256, model_code transformers, device cuda x4 (NVIDIA GeForce RTX 3090).

## Test

| Complexity | Correct | Answer in strict format | No formula found | Formula stlgen can't read |
|---|---|---|---|---|
| 1 | 21/30 (70%) | 30/30 (100%) | 0 | 2 |
| 2 | 16/25 (64%) | 25/25 (100%) | 0 | 3 |
| 3 | 15/25 (60%) | 25/25 (100%) | 0 | 1 |
| 4+ | 7/15 (47%) | 15/15 (100%) | 0 | 1 |
| all | 59/95 (62%) | 95/95 (100%) | 0 | 7 |

Mean over complexities: **60.2%**.

| Complexity | equivalent | renamed | near | different | unparseable | of the different, same meaning for stlsat |
|---|---|---|---|---|---|---|
| 1 | 10 | 5 | 6 | 7 | 2 | 0 |
| 2 | 5 | 7 | 3 | 7 | 3 | 0 |
| 3 | 7 | 1 | 6 | 10 | 1 | 0 |
| 4+ | 1 | 3 | 2 | 8 | 1 | 1 |

Generic domain: 26/43 (60%); specific: 33/52 (63%).

## Paraphrases

| Complexity | Correct | Answer in strict format | No formula found | Formula stlgen can't read |
|---|---|---|---|---|
| 1 | 140/176 (80%) | 176/176 (100%) | 0 | 6 |
| 2 | 91/139 (65%) | 139/139 (100%) | 0 | 16 |
| 3 | 100/141 (71%) | 141/141 (100%) | 0 | 3 |
| 4+ | 46/88 (52%) | 87/88 (99%) | 1 | 4 |
| all | 377/544 (69%) | 543/544 (100%) | 1 | 29 |

Mean over complexities: **67.1%**.

| Complexity | equivalent | renamed | near | different | unparseable | of the different, same meaning for stlsat |
|---|---|---|---|---|---|---|
| 1 | 69 | 35 | 36 | 30 | 6 | 0 |
| 2 | 26 | 48 | 11 | 38 | 16 | 0 |
| 3 | 48 | 18 | 33 | 39 | 3 | 1 |
| 4+ | 6 | 24 | 14 | 39 | 5 | 2 |

Generic domain: 168/244 (69%); specific: 209/300 (70%).

Per original description (95): every paraphrase correct 41, none 13, some 41.

## The answers (test)

| Complexity | id | dataset's formula | model's formula | level | stlsat | correct | answer as written |
|---|---|---|---|---|---|---|---|
| 1 | W1991698050:F2:D1 | `F[1,2) (q_1 > 0.4)` | `F[1,2) (q1 > 0.4)` | renamed | equivalent | yes | {"formula": "F[1,2) (q1 > 0.4)"} |
| 1 | W2048178754:F1:D1 | `F[0,1) varphi` | `F[0,1] varphi` | near | - | yes | {"formula": "F[0,1] varphi"} |
| 1 | W2280377303:F1:D1 | `F[3,4] varphi` | `F[3,4] varphi` | equivalent | equivalent | yes | {"formula": "F[3,4] varphi"} |
| 1 | W2797213222:F2:D1 | `G[2,inf] (x >= 10)` | `G[2,inf] (x > 10)` | near | - | yes | {"formula": "G[2,inf] (x > 10)"} |
| 1 | W2952283602:F1:D1 | `a U[0,2) b` | `G[0,2] ((letter == 'b') -> (exists t in [0, time) such that (letter[t] == 'a') && (forall s in [t, time) (letter[s] == 'a'))))` | unparseable | - | no | {"formula": "G[0,2] ((letter == 'b') -> (exists t in [0, time) such that (letter[t] == 'a') && (forall s in [t, time) (letter[s] == 'a'))))"} |
| 1 | W2956034981:F2:D1 | `F[1,2) (x_1 > 0.4)` | `F[1,2) (x1 > 0.4)` | renamed | equivalent | yes | {"formula": "F[1,2) (x1 > 0.4)"} |
| 1 | W2962741219:P1:D1 | `G[0,tau] (x < pi)` | `G[0,tau] (x < pi)` | equivalent | equivalent | yes | {"formula": "G[0,tau] (x < pi)"} |
| 1 | W2965407852:F2:D1 | `G[2,inf] (y >= 10)` | `G[2,inf] (y > 10)` | near | - | yes | {"formula": "G[2,inf] (y > 10)"} |
| 1 | W3010683210:F1:D1 | `G[0,5] (x > 20)` | `G[0,5] (x > 20)` | equivalent | equivalent | yes | {"formula": "G[0,5] (x > 20)"} |
| 1 | W3010683210:F3:D1 | `(x == 1) U[0,5] (y > 10)` | `F[0,5] (y > 10) && G[0,̄t] (x == 1)` | unparseable | - | no | {"formula": "F[0,5] (y > 10) && G[0,̄t] (x == 1)"} |
| 1 | W3199845923:F1:D1 | `F[0,5] (r_x >= 3)` | `F[0,5] (r_x >= 3.0)` | equivalent | equivalent | yes | {"formula": "F[0,5] (r_x >= 3.0)"} |
| 1 | W4287819372:F1:D1 | `(sigma_1 > 5) U[0,10] (sigma_2 < 0.2)` | `G[0,inf] ((battery_level < 0.2) -> (F[0,10] (velocity > 5)))` | different | incomparable | no | {"formula": "G[0,inf] ((battery_level < 0.2) -> (F[0,10] (velocity > 5)))"} |
| 1 | W4312994663:F1:D1 | `F[0,5] varphi_B` | `F[0,5] in_B` | renamed | equivalent | yes | {"formula": "F[0,5] in_B"} |
| 1 | W4318812138:F1:D1 | `F[3,4] pi` | `F[3,4] pi` | equivalent | equivalent | yes | {"formula": "F[3,4] pi"} |
| 1 | W4362469730:F3:D1 | `F[0,6] (x_4 <= 10)` | `F[0,6] (vehicles_link4 < 10)` | near | - | yes | {"formula": "F[0,6] (vehicles_link4 < 10)"} |
| 1 | W4386889431:F26:D1 | `G[0,15] (altitude > 0)` | `G[0,15] (altitude > 0)` | equivalent | equivalent | yes | {"formula": "G[0,15] (altitude > 0)"} |
| 1 | W4386889431:F30:D1 | `F[0,10] (x < 5)` | `F[0,10] (x < 5)` | equivalent | equivalent | yes | {"formula": "F[0,10] (x < 5)"} |
| 1 | W4390396230:F7:D1 | `brake U[0,2] no_obstacle` | `G[0,inf] (brake_triggered -> (F[0,2] (no_obstacle_unsafe_distance)))` | different | incomparable | no | {"formula": "G[0,inf] (brake_triggered -> (F[0,2] (no_obstacle_unsafe_distance)))"} |
| 1 | W4402366853:F7:D1 | `F[0,10] (v < 2)` | `F[0,10] (velocity < 2)` | renamed | equivalent | yes | {"formula": "F[0,10] (velocity < 2)"} |
| 1 | W4411552192:F2:D1 | `F[0,200] (speed > 0.5)` | `G[0,inf] (speed > 0.5)` | different | stronger | no | {"formula": "G[0,inf] (speed > 0.5)"} |
| 1 | W4414808100:F4:D1 | `G[30,630] (theta <= 14.2)` | `G[30,630] (theta < 14.2)` | near | - | yes | {"formula": "G[30,630] (theta < 14.2)"} |
| 1 | W7123348934:F3:D1 | `G[0,inf] (x_1 < 2)` | `G[0,inf] (x_1 <= 2.0)` | near | - | yes | {"formula": "G[0,inf] (x_1 <= 2.0)"} |
| 1 | W7140135260:F1:D1 | `G[600,700] (x <= 200)` | `G[0,inf] (F[600,700] (blood_sugar <= 200))` | different | incomparable | no | {"formula": "G[0,inf] (F[600,700] (blood_sugar <= 200))"} |
| 1 | W7167737389:F2:D1 | `F[0,10] (x < 10)` | `F[0,10] (x < 10)` | equivalent | equivalent | yes | {"formula": "F[0,10] (x < 10)"} |
| 1 | arxiv_1606.06355:F1:D3 | `G[0,4) psi` | `G[0,4] ((x >= -1) && (x <= 1) && (y >= -1) && (y <= 1))` | different | sat_skipped | no | {"formula": "G[0,4] ((x >= -1) && (x <= 1) && (y >= -1) && (y <= 1))"} |
| 1 | arxiv_1606.06355:F3:D1 | `G[0,4) psi` | `G[0,4] ((x >= -1) && (x <= 1) && (y >= -1) && (y <= 1))` | different | sat_skipped | no | {"formula": "G[0,4] ((x >= -1) && (x <= 1) && (y >= -1) && (y <= 1))"} |
| 1 | arxiv_2411.00117:F3:D1 | `true U[5,5] a` | `F[5,5] a` | equivalent | equivalent | yes | {"formula": "F[5,5] a"} |
| 1 | arxiv_2512.06973:F10:D1 | `F[2,5] Reg_2` | `G[2,5] Reg_2` | different | stronger | no | {"formula": "G[2,5] Reg_2"} |
| 1 | arxiv_2609.34270:F1:D1 | `F[0,30] p_goal` | `F[0,30] goal_reached` | renamed | equivalent | yes | {"formula": "F[0,30] goal_reached"} |
| 1 | arxiv_cs_0702120:F1:D1 | `F[3,4] varphi` | `F[3,4] varphi` | equivalent | equivalent | yes | {"formula": "F[3,4] varphi"} |
| 2 | W1511164163:F5:D1 | `G[90,200] ((82 < V_R) && (V_R < 88))` | `G[90,200] ((repressor_fraction >= 0.82) && (repressor_fraction <= 0.88))` | different | incomparable | yes, as the alternative `G[90,200] ((0.82 < V_R) && (V_R < 0.88))` | {"formula": "G[90,200] ((repressor_fraction >= 0.82) && (repressor_fraction <= 0.88))"} |
| 2 | W2221585980:F13:D1 | `F[0,30] G[0,10] (speed > 100)` | `F[0,30] (speed > 100) && G[0,10] (speed > 100)` | different | stronger | no | {"formula": "F[0,30] (speed > 100) && G[0,10] (speed > 100)"} |
| 2 | W2233433391:F2:D1 | `G[0,inf] F[0,10] green` | `G[0,inf] (F[0,10] in_green)` | renamed | equivalent | yes | {"formula": "G[0,inf] (F[0,10] in_green)"} |
| 2 | W2470448410:F6:D1 | `G[0,inf] (phi -> psi)` | `G[0,inf] ((battery_state_low) -> (altitude < threshold_low))` | different | sat_skipped | no | {"formula": "G[0,inf] ((battery_state_low) -> (altitude < threshold_low))"} |
| 2 | W2470448410:F6:D2 | `G[0,inf] (phi -> psi)` | `G[0,inf] (altitude > threshold -> battery_reserve_sufficient)` | different | sat_skipped | no | {"formula": "G[0,inf] (altitude > threshold -> battery_reserve_sufficient)"} |
| 2 | W2531762107:P9:D1 | `G[0,tau_1) F[0,tau_2) phi_t1` | `G[0,tau_1] F[0,tau_2] phi_t1` | near | - | yes | {"formula": "G[0,tau_1] F[0,tau_2] phi_t1"} |
| 2 | W2941720440:F3:D1 | `F[0,5] G[0,10] (sigma_1 > 0)` | `F[0,5] (sigma_1 > 0) && G[0,10] (sigma_1 > 0)` | different | stronger | no | {"formula": "F[0,5] (sigma_1 > 0) && G[0,10] (sigma_1 > 0)"} |
| 2 | W2962741219:F4:D1 | `F[0,1] G[0,2] (x > 1)` | `F[0,1] (G[t_1, t_1 + 2] (x > 1))` | unparseable | - | no | {"formula": "F[0,1] (G[t_1, t_1 + 2] (x > 1))"} |
| 2 | W3008764564:F16:D1 | `G[0,inf] (g_1 U[0,inf] a_1_g)` | `green_1 U[0,inf] amber_1` | near | - | yes | {"formula": "green_1 U[0,inf] amber_1"} |
| 2 | W3024720992:P1:D1 | `G[0,tau] ((x > c_1) && (y < c_2))` | `G[0,tau] ((x > c_1) && (y < c_2))` | equivalent | equivalent | yes | {"formula": "G[0,tau] ((x > c_1) && (y < c_2))"} |
| 2 | W3181989132:F13:D1 | `F[0,2] G[0,8] (\|x\| < 0.3)` | `F[0,2] (G[0,8] ((x >= -0.3) && (x <= 0.3)))` | near | - | yes | {"formula": "F[0,2] (G[0,8] ((x >= -0.3) && (x <= 0.3)))"} |
| 2 | W4386889431:F27:D1 | `G[30,35] ((87 <= pressure) && (pressure <= 87.5))` | `G[30,35] ((pressure >= 87) && (pressure <= 87.5))` | equivalent | equivalent | yes | {"formula": "G[30,35] ((pressure >= 87) && (pressure <= 87.5))"} |
| 2 | W4391020624:F7:D1 | `F[20,42] G[0,3] gamma_C` | `G[20,45] (in_changer -> F[0,3] G[0,3] in_changer)` | different | incomparable | no | {"formula": "G[20,45] (in_changer -> F[0,3] G[0,3] in_changer)"} |
| 2 | W4404278136:F6:D1 | `G[0,20] !b` | `G[0,0.020] !b` | unparseable | - | no | {"formula": "G[0,0.020] !b"} |
| 2 | arxiv_2207.00627:F20:D1 | `F[0,20] (lampOn \|\| fireOn)` | `F[0,20] (lamp_on \|\| fire_on)` | renamed | equivalent | yes | {"formula": "F[0,20] (lamp_on \|\| fire_on)"} |
| 2 | arxiv_2304.03849:F1:D1 | `!(true U[0,2] (\|s\| > 2))` | `G[0,2] (\|s\| <= 2)` | equivalent | equivalent | yes | {"formula": "G[0,2] (\|s\| <= 2)"} |
| 2 | arxiv_2601.13743:F2:D1 | `G[0,30] ((speed < 90) && (RPM < 4000))` | `G[0,30] ((speed < 90) && (RPM < 4000))` | equivalent | equivalent | yes | {"formula": "G[0,30] ((speed < 90) && (RPM < 4000))"} |
| 2 | arxiv_2603.06947:F1:D1 | `F[0,10] G[0,5] (S >= alpha)` | `F[0,10] G[t,t+5] (S >= alpha)` | unparseable | - | no | {"formula": "F[0,10] G[t,t+5] (S >= alpha)"} |
| 2 | arxiv_2604.12092:F1:D1 | `F[0,10] G[0,2] (y >= 5)` | `F[0,11] (y >= 5) && G[0,3] (y >= 5)` | different | stronger | no | {"formula": "F[0,11] (y >= 5) && G[0,3] (y >= 5)"} |
| 2 | arxiv_2604.14440:F3:D1 | `F[100,200] G[0,300] (x < 0)` | `F[100,200] (G[0,300] (x < 0))` | equivalent | equivalent | yes | {"formula": "F[100,200] (G[0,300] (x < 0))"} |
| 2 | arxiv_2607.18731:F1:D1 | `G[55,75] !Danger_Zone` | `G[55,75] !in_danger_zone` | renamed | equivalent | yes | {"formula": "G[55,75] !in_danger_zone"} |
| 2 | arxiv_2609.33287:F11:D1 | `G[0,2] (at_zone -> planner_active)` | `G[0,2] (parking_approach_active -> parking_planner_active)` | renamed | equivalent | yes | {"formula": "G[0,2] (parking_approach_active -> parking_planner_active)"} |
| 2 | arxiv_2609.33287:F12:D1 | `F[0,2] (at_zone -> planner_active)` | `F[0,2] ((vehicle_at_parking_approach_zone) -> (parking_planner_active))` | renamed | equivalent | yes | {"formula": "F[0,2] ((vehicle_at_parking_approach_zone) -> (parking_planner_active))"} |
| 2 | arxiv_2609.33287:F7:D1 | `G[0,inf] (service_brake && parking_brake)` | `G[0,inf] (service_brake_available && parking_brake_available)` | renamed | equivalent | yes | {"formula": "G[0,inf] (service_brake_available && parking_brake_available)"} |
| 2 | arxiv_2609.33287:F8:D1 | `G[0,inf] (service_brake && parking_brake)` | `G[0,inf] (service_brake_available && parking_brake_available)` | renamed | equivalent | yes | {"formula": "G[0,inf] (service_brake_available && parking_brake_available)"} |
| 3 | W1511164163:P1:D1 | `F[0,T] G[0,T_1] F[0,T_2] (X_i >= th_high)` | `G[0,T] (F[T_1,T_1] (F[0,T_2] (X_i >= th_high)))` | different | incomparable | no | {"formula": "G[0,T] (F[T_1,T_1] (F[0,T_2] (X_i >= th_high)))"} |
| 3 | W1935692274:F1:D1 | `(G[0,2] mu_1) && (F[0,3] mu_2)` | `G[0,2] mu_1 && F[0,3] mu_2` | equivalent | equivalent | yes | {"formula": "G[0,2] mu_1 && F[0,3] mu_2"} |
| 3 | W2221585980:F17:D1 | `(F[0,40] (speed > 100)) -> (F[0,30] (rpm > 3000))` | `G[0,inf] ((F[0,40] (speed > 100)) -> (F[0,30] (engine_speed > 3000)))` | near | - | yes | {"formula": "G[0,inf] ((F[0,40] (speed > 100)) -> (F[0,30] (engine_speed > 3000)))"} |
| 3 | W2221585980:F5:D1 | `G[0,40] ((dist < d) -> (G[0,20] (v < v_max)))` | `G[0,40] ((distance_to_target < d) -> (G[0,20] (speed <= v_max)))` | near | - | yes | {"formula": "G[0,40] ((distance_to_target < d) -> (G[0,20] (speed <= v_max)))"} |
| 3 | W2221585980:F8:D1 | `G[0,5] ((speed > 100) -> (G[0,5] (rpm > 4000)))` | `G[0,5] ((speed > 100) -> (G[0,5] (rpm > 4000)))` | equivalent | equivalent | yes | {"formula": "G[0,5] ((speed > 100) -> (G[0,5] (rpm > 4000)))"} |
| 3 | W2233433391:F4:D1 | `G[0,inf] F[0,5] (green && red)` | `G[0,inf] ((agent_1_in_green && agent_2_in_red) -> F[0,5] (agent_1_in_green && agent_2_in_red))` | different | weaker | no | {"formula": "G[0,inf] ((agent_1_in_green && agent_2_in_red) -> F[0,5] (agent_1_in_green && agent_2_in_red))"} |
| 3 | W2549790574:F36:D1 | `G[0,30] ((speed > 100) -> (G[0,40] (rpm > 4000)))` | `G[0,30] ((speed > 100) -> (G[0,40] (rpm > 4000)))` | equivalent | equivalent | yes | {"formula": "G[0,30] ((speed > 100) -> (G[0,40] (rpm > 4000)))"} |
| 3 | W2571592482:F5:D1 | `!F[0,100] G[0,1] (FuelFlowRate == 0)` | `G[0,100] (!(F[0,1] (fuel_flow_rate == 0)))` | different | stronger | no | {"formula": "G[0,100] (!(F[0,1] (fuel_flow_rate == 0)))"} |
| 3 | W2626784874:P4:D1 | `(G[t_1,t_2] varphi_1) && (F[t_2,t_3] varphi_2)` | `G[t_1,t_2] varphi_1 && F[t_2,t_3] varphi_2 -> varphi_3` | different | sat_skipped | no | {"formula": "G[t_1,t_2] varphi_1 && F[t_2,t_3] varphi_2 -> varphi_3"} |
| 3 | W2724829812:F9:D1 | `F[0,inf] (on && (F(0,5] on))` | `F[0,5] (on_pressed && F[0,5] on_pressed)` | different | incomparable | no | {"formula": "F[0,5] (on_pressed && F[0,5] on_pressed)"} |
| 3 | W2965407852:F3:D1 | `G[0,inf] ((y <= -10) -> (F[0,2] (y >= 10)))` | `G[0,inf] ((y < -10) -> (F[0,2] (y > 10)))` | near | - | yes | {"formula": "G[0,inf] ((y < -10) -> (F[0,2] (y > 10)))"} |
| 3 | W2972234768:F2:D1 | `(G[0,30] (RPM <= 4000)) && (G[0,30] (Speed <= 100))` | `G[0,30] ((rpm < 4000) && (speed < 100))` | near | - | yes | {"formula": "G[0,30] ((rpm < 4000) && (speed < 100))"} |
| 3 | W3046650501:F12:D1 | `F[0,inf] G[0,1] ((s > 0.4) && (s < 0.6))` | `G[0,inf] (phi)` | different | sat_skipped | no | {"formula": "G[0,inf] (phi)"} |
| 3 | W3166517978:F1:D1 | `G[0,inf] (p -> (true U[0,5] q))` | `G[0,inf] (p -> F[0,5] q)` | equivalent | equivalent | yes | {"formula": "G[0,inf] (p -> F[0,5] q)"} |
| 3 | W3206558114:F2:D1 | `G[0,inf] !((d_h < 500) && (d_v < 100))` | `G[0,inf] !((d_h < 500) && (d_v < 100))` | equivalent | equivalent | yes | {"formula": "G[0,inf] !((d_h < 500) && (d_v < 100))"} |
| 3 | W4290087497:F2:D1 | `G[2,4] ((x_0 - x_1 >= 4) -> (F[3,10] (x_0 - x_1 <= -3)))` | `G[2,4] ((x0 - x1 >= 4) -> (F[3,13] (x0 - x1 <= -3)))` | different | weaker | yes, as the alternative `G[2,4] ((x_0 - x_1 >= 4) -> (F[3,13] (x_0 - x_1 <= -3)))` | {"formula": "G[2,4] ((x0 - x1 >= 4) -> (F[3,13] (x0 - x1 <= -3)))"} |
| 3 | W4293399542:F16:D1 | `F[0,inf] G[0,inf] !b` | `G[0,inf] (!b)` | different | stronger | no | {"formula": "G[0,inf] (!b)"} |
| 3 | W4311273059:F1:D1 | `(G[0,10] (PACE_COUNT <= 15)) && (F[0,10] (PACE_COUNT >= 8))` | `G[0,10] (pace_count < 15) && F[0,10] (pace_count > 8)` | near | - | yes | {"formula": "G[0,10] (pace_count < 15) && F[0,10] (pace_count > 8)"} |
| 3 | W4312828861:F1:D1 | `F[10,20] ((G[0,5] (x >= 0)) U[0,inf] (y <= 0))` | `G[10,20] (F[0,5] (x > 0) && (x > 0) U[0,5] (y < 0))` | different | stronger | no | {"formula": "G[10,20] (F[0,5] (x > 0) && (x > 0) U[0,5] (y < 0))"} |
| 3 | W4362469730:F5:D1 | `F[0,6] ((x_3 <= 10) && (x_4 <= 10) && (x_5 <= 10))` | `F[0,6] ((vehicles_link3 < 10) && (vehicles_link4 < 10) && (vehicles_link5 < 10))` | near | - | yes | {"formula": "F[0,6] ((vehicles_link3 < 10) && (vehicles_link4 < 10) && (vehicles_link5 < 10))"} |
| 3 | W4403799341:P3:D1 | `G[0,inf] (P -> (G[0,k] Q))` | `G[0,inf] ((P) -> (Q U[0,k] false))` | different | stronger | no | {"formula": "G[0,inf] ((P) -> (Q U[0,k] false))"} |
| 3 | W4412953666:F16:D1 | `G[0,inf] (ReqNewGear -> (F[150,1205] NewGear))` | `G[0,inf] ((shift_request) -> (F[0.150,1.205] gear_changed))` | unparseable | - | no | {"formula": "G[0,inf] ((shift_request) -> (F[0.150,1.205] gear_changed))"} |
| 3 | arxiv_2305.09116:P5:D1 | `(G[a,b] varphi_1) && (F[b,c] varphi_2)` | `G[a,b] varphi_1 && F[b,c] varphi_2` | equivalent | equivalent | yes | {"formula": "G[a,b] varphi_1 && F[b,c] varphi_2"} |
| 3 | arxiv_2604.24540:F2:D1 | `G[0,inf] (ControlLoopStart -> (F[0,12] ControlLoopFinish))` | `G[0,inf] (ControlLoopStart -> F[0,12] ControlLoopFinish)` | equivalent | equivalent | yes | {"formula": "G[0,inf] (ControlLoopStart -> F[0,12] ControlLoopFinish)"} |
| 3 | arxiv_2604.24540:F2:D2 | `G[0,inf] (ControlLoopStart -> (F[0,12] ControlLoopFinish))` | `G[0,inf] ((condition) -> (F[0,12] consequent))` | renamed | equivalent | yes | {"formula": "G[0,inf] ((condition) -> (F[0,12] consequent))"} |
| 4+ | W2531762107:P3:D1 | `(G[0,tau_1) p_region1) && (F[tau_2,tau_3) (p_region2 && (F[tau_4,tau_5) p_region1)))` | `G[0,inf] ((in_region_1) U[0,tau_1] (in_region_2) && (in_region_2) U[tau_2,tau_3] (in_region_1) && (in_region_1) U[tau_4,tau_5] (in_region_1))` | different | stronger | no | {"formula": "G[0,inf] ((in_region_1) U[0,tau_1] (in_region_2) && (in_region_2) U[tau_2,tau_3] (in_region_1) && (in_region_1) U[tau_4,tau_5] (in_region_1))"} |
| 4+ | W2965407852:P4:D1 | `G[0,inf] ((W_i_s && !D_i_s) -> (F[0,t_1] (D_i_s \|\| !W_i_s)))` | `G[0,inf] ((visible_i && !detected_by_s) -> (F[0,t_1] (detected_by_s \|\| !visible_i)))` | renamed | equivalent | yes | {"formula": "G[0,inf] ((visible_i && !detected_by_s) -> (F[0,t_1] (detected_by_s \|\| !visible_i)))"} |
| 4+ | W3007704824:F1:D1 | `G[0,inf] (alarm -> ((F[0,10] allclear) \|\| (F[10,10] shutdown)))` | `G[0,inf] ((alarm) -> ((F[10,10] shutdown) R[0,10] all_clear))` | different | stronger | no | {"formula": "G[0,inf] ((alarm) -> ((F[10,10] shutdown) R[0,10] all_clear))"} |
| 4+ | W3008764564:F22:D1 | `G[0,inf] ((detect && !g_1) -> (F[0,3] g_1))` | `G[0,inf] (((car_detected_R1) && !(traffic_light_green)) -> (F[0,3] traffic_light_green))` | renamed | equivalent | yes | {"formula": "G[0,inf] (((car_detected_R1) && !(traffic_light_green)) -> (F[0,3] traffic_light_green))"} |
| 4+ | W3008764564:P1:D1 | `G[0,inf] (searching -> (F[1,T_s] !searching))` | `G[0,inf] (searching -> F[0,T_max] !searching)` | different | equivalent | yes | {"formula": "G[0,inf] (searching -> F[0,T_max] !searching)"} |
| 4+ | W3046650501:F8:D1 | `(F[0,inf] G[0,5] inside_B1) && (G[0,inf] !inside_B3) && (G[0,inf] !inside_C)` | `F[0,inf] (G[0,5] in_B1) && (G[0,inf] (!in_B3) && !in_C)` | near | - | yes | {"formula": "F[0,inf] (G[0,5] in_B1) && (G[0,inf] (!in_B3) && !in_C)"} |
| 4+ | W4312994663:F4:D1 | `(F[0,inf] varphi_L_1) && (G[12,17] !varphi_L_2) && (F[0,inf] varphi_L_3) && (F[8,12] varphi_L_4)` | `G[0,inf] ((in_L1 \|\| in_L3) && (!in_L2 R[12,17] false) && F[8,12] in_L4)` | different | incomparable | no | {"formula": "G[0,inf] ((in_L1 \|\| in_L3) && (!in_L2 R[12,17] false) && F[8,12] in_L4)"} |
| 4+ | W4388964848:P8:D1 | `!mu_st -> (F[0,tau_tr] G[0,tau_st] mu_st)` | `G[0,inf] ((!mu_st) -> (F[0,tau_tr] (G[tau_tr,tau_tr+tau_st] mu_st)))` | unparseable | - | no | {"formula": "G[0,inf] ((!mu_st) -> (F[0,tau_tr] (G[tau_tr,tau_tr+tau_st] mu_st)))"} |
| 4+ | W4389115883:F3:D1 | `(F[0,5] p) -> (G[6,15] !p)` | `G[0,5] (bad_event -> G[6,15] !bad_event)` | different | incomparable | no | {"formula": "G[0,5] (bad_event -> G[6,15] !bad_event)"} |
| 4+ | W4391021338:F7:D1 | `(F[0,6] A_1) && (G[14,15] A_2) && (F[22,25] A_3)` | `(F[0,6] in_A1) && (G[14,15] in_A2) && (F[22,25] in_A3)` | renamed | equivalent | yes | {"formula": "(F[0,6] in_A1) && (G[14,15] in_A2) && (F[22,25] in_A3)"} |
| 4+ | W4404706362:F2:D1 | `(G[0,1] !b) && (G[0,inf] (a -> (G[0,10] !b)))` | `G[0,1] (!b) && G[0,inf] ((a) -> (!F[0,10] b))` | equivalent | equivalent | yes | {"formula": "G[0,1] (!b) && G[0,inf] ((a) -> (!F[0,10] b))"} |
| 4+ | W4406233973:F1:D1 | `(F[0,5] G[58,66] (x >= 0.05)) && (G[14,31] (x < 0.3)) && (G[45,52] (x < 0.04))` | `F[0,5] (G[58,66] (signal >= 0.05) && G[14,31] (signal < 0.3) && G[45,52] (signal < 0.04))` | different | incomparable | no | {"formula": "F[0,5] (G[58,66] (signal >= 0.05) && G[14,31] (signal < 0.3) && G[45,52] (signal < 0.04))"} |
| 4+ | W4413521524:F14:D1 | `(G[4,6] (x_1 >= 9)) && (F[10,12] (x_1 <= -10)) && (G[16,18] (x_1 <= -12)) && (F[22,24] (x_1 >= 13)) && (G[28,30] (x_1 <= -15))` | `G[4,6] (x1 > 9) && F[10,12] (x1 <= -10) && G[16,18] (x1 <= -12) && F[22,24] (x1 > 13) && G[24,inf] (x1 <= -15)` | different | stronger | no | {"formula": "G[4,6] (x1 > 9) && F[10,12] (x1 <= -10) && G[16,18] (x1 <= -12) && F[22,24] (x1 > 13) && G[24,inf] (x1 <= -15)"} |
| 4+ | arxiv_1606.06355:F6:D1 | `G[0,inf] ((F[0,40) psi_A) && (F[0,40) psi_B) && (F[0,40) psi_C))` | `G[0,inf] (F[0,40] in_A) && G[0,inf] (F[0,40] in_B) && G[0,inf] (F[0,40] in_C)` | near | - | yes | {"formula": "G[0,inf] (F[0,40] in_A) && G[0,inf] (F[0,40] in_B) && G[0,inf] (F[0,40] in_C)"} |
| 4+ | arxiv_2304.14886:F4:D1 | `(G[0,100] !((x - p_x < 1) && (x - p_x > -1) && (y - p_y < 1) && (y - p_y > -1))) && (F[90,100] ((x - 0 < 0.1) && (x - 0 > -0.1) && (y - 0 < 0.1) && (y - 0 > -0.1)))` | `G[0,100] !((\|x - p_x\| < 1) && (\|y - p_y\| < 1)) && F[0,10] (\|x\| < 0.1 && \|y\| < 0.1)` | different | incomparable | no | {"formula": "G[0,100] !((\|x - p_x\| < 1) && (\|y - p_y\| < 1)) && F[0,10] (\|x\| < 0.1 && \|y\| < 0.1)"} |
