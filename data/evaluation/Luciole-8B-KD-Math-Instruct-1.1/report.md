# Luciole-8B-KD-Math-Instruct-1.1 on the test set

Each description of the test set (step 10) given to the model with the round trip's prompt; the answer compared with the dataset's formula by the comparator, then stlsat (`src/evaluation/evaluate.py`). Correct: equivalent, renamed or near, or the same meaning for stlsat. Mean over complexities: the plain mean of the four accuracies, each counting the same. Strict format: the answer is the JSON alone (generation stops when the JSON is closed, so only text before it counts against).

Generation: backend transformers, dtype bfloat16, decoding greedy, max_new_tokens 256, model_code transformers, device cuda x2 (NVIDIA GeForce RTX 3090).

## Test

| Complexity | Correct | Answer in strict format | No formula found | Formula stlgen can't read |
|---|---|---|---|---|
| 1 | 16/30 (53%) | 29/30 (97%) | 1 | 4 |
| 2 | 3/25 (12%) | 25/25 (100%) | 0 | 7 |
| 3 | 5/25 (20%) | 23/25 (92%) | 2 | 11 |
| 4+ | 1/15 (7%) | 15/15 (100%) | 0 | 6 |
| all | 25/95 (26%) | 92/95 (97%) | 3 | 28 |

Mean over complexities: **23.0%**.

| Complexity | equivalent | renamed | near | different | unparseable | of the different, same meaning for stlsat |
|---|---|---|---|---|---|---|
| 1 | 8 | 3 | 5 | 9 | 5 | 0 |
| 2 | 2 | 1 | 0 | 15 | 7 | 0 |
| 3 | 2 | 1 | 2 | 7 | 13 | 0 |
| 4+ | 0 | 0 | 1 | 8 | 6 | 0 |

Generic domain: 17/43 (40%); specific: 8/52 (15%).

## Paraphrases

| Complexity | Correct | Answer in strict format | No formula found | Formula stlgen can't read |
|---|---|---|---|---|
| 1 | 97/176 (55%) | 174/176 (99%) | 1 | 45 |
| 2 | 24/139 (17%) | 136/139 (98%) | 2 | 72 |
| 3 | 30/141 (21%) | 139/141 (99%) | 0 | 64 |
| 4+ | 13/88 (15%) | 84/88 (95%) | 4 | 30 |
| all | 164/544 (30%) | 533/544 (98%) | 7 | 211 |

Mean over complexities: **27.1%**.

| Complexity | equivalent | renamed | near | different | unparseable | of the different, same meaning for stlsat |
|---|---|---|---|---|---|---|
| 1 | 55 | 21 | 21 | 33 | 46 | 0 |
| 2 | 11 | 11 | 1 | 42 | 74 | 1 |
| 3 | 12 | 6 | 12 | 47 | 64 | 0 |
| 4+ | 0 | 6 | 6 | 42 | 34 | 1 |

Generic domain: 96/244 (39%); specific: 68/300 (23%).

Per original description (95): every paraphrase correct 7, none 45, some 43.

## The answers (test)

| Complexity | id | dataset's formula | model's formula | level | stlsat | correct | answer as written |
|---|---|---|---|---|---|---|---|
| 1 | W1991698050:F2:D1 | `F[1,2) (q_1 > 0.4)` | `(F[1,2] q1 > 0.4) && (true <-> (F[1,2] q1 > 0.4))` | near | - | yes | {"formula": "(F[1,2] q1 > 0.4) && (true <-> (F[1,2] q1 > 0.4))"}   |
| 1 | W2048178754:F1:D1 | `F[0,1) varphi` | `(F[0,1] varphi)` | near | - | yes | {"formula": "(F[0,1] varphi)"} |
| 1 | W2280377303:F1:D1 | `F[3,4] varphi` | `(F[3,4] varphi)` | equivalent | equivalent | yes | {"formula": "(F[3,4] varphi)"} |
| 1 | W2797213222:F2:D1 | `G[2,inf] (x >= 10)` | `G[2,inf] (x > 10)` | near | - | yes | {"formula": "G[2,inf] (x > 10)"} |
| 1 | W2952283602:F1:D1 | `a U[0,2) b` | `(word_has_b U[0,2] (b_preceded_by_a*))` | unparseable | - | no | {"formula": "(word_has_b U[0,2] (b_preceded_by_a*))"} |
| 1 | W2956034981:F2:D1 | `F[1,2) (x_1 > 0.4)` | `(F[1,2] (x1 > 0.4))` | near | - | yes | {"formula": "(F[1,2] (x1 > 0.4))"} |
| 1 | W2962741219:P1:D1 | `G[0,tau] (x < pi)` | `G[0,tau] (x < pi)` | equivalent | equivalent | yes | {"formula": "G[0,tau] (x < pi)"} |
| 1 | W2965407852:F2:D1 | `G[2,inf] (y >= 10)` | `G[2,inf] (y > 10)` | near | - | yes | {"formula": "G[2,inf] (y > 10)"} |
| 1 | W3010683210:F1:D1 | `G[0,5] (x > 20)` | `G[0,5] (x > 20)` | equivalent | equivalent | yes | {"formula": "G[0,5] (x > 20)"} |
| 1 | W3010683210:F3:D1 | `(x == 1) U[0,5] (y > 10)` | `(F[0,5] (y > 10)) && (G[0,T_t] (x == 1))` | different | sat_skipped | no | {"formula": "(F[0,5] (y > 10)) && (G[0,T_t] (x == 1))"}   |
| 1 | W3199845923:F1:D1 | `F[0,5] (r_x >= 3)` | `(F[0,5] (r_x >= 3.0))` | equivalent | equivalent | yes | {"formula": "(F[0,5] (r_x >= 3.0))"} |
| 1 | W4287819372:F1:D1 | `(sigma_1 > 5) U[0,10] (sigma_2 < 0.2)` | `(velocity > 5) U[0,10] (!battery_level < 0.2)` | different | incomparable | no | {"formula": "(velocity > 5) U[0,10] (!battery_level < 0.2)"} |
| 1 | W4312994663:F1:D1 | `F[0,5] varphi_B` | `F[0,5] in_B` | renamed | equivalent | yes | {"formula": "F[0,5] in_B"} |
| 1 | W4318812138:F1:D1 | `F[3,4] pi` | `F[3,4] pi` | equivalent | equivalent | yes | {"formula": "F[3,4] pi"} |
| 1 | W4362469730:F3:D1 | `F[0,6] (x_4 <= 10)` | `(F[0,d] (vehicles_4 < 10))` | different | sat_skipped | no | {"formula": "(F[0,d] (vehicles_4 < 10))"} |
| 1 | W4386889431:F26:D1 | `G[0,15] (altitude > 0)` | `(altitude > 0) U[0,15]` | unparseable | - | no | {"formula": "(altitude > 0) U[0,15]"}   |
| 1 | W4386889431:F30:D1 | `F[0,10] (x < 5)` | `(F[0,10] (x < 5))` | equivalent | equivalent | yes | {"formula": "(F[0,10] (x < 5))"} |
| 1 | W4390396230:F7:D1 | `brake U[0,2] no_obstacle` | `(brake_triggered U[0,2] (!obstacle_in_unsafe_distance))` | different | incomparable | no | {"formula": "(brake_triggered U[0,2] (!obstacle_in_unsafe_distance))"} |
| 1 | W4402366853:F7:D1 | `F[0,10] (v < 2)` | `(F[0,10] (velocity < 2))` | renamed | equivalent | yes | {"formula": "(F[0,10] (velocity < 2))"} |
| 1 | W4411552192:F2:D1 | `F[0,200] (speed > 0.5)` | `!F[0,200] (speed > 0.5)` | different | incomparable | no | {"formula": "!F[0,200] (speed > 0.5)"} |
| 1 | W4414808100:F4:D1 | `G[30,630] (theta <= 14.2)` | `G[0,630] ((theta < 14.2) U[30,630])` | unparseable | - | no | {"formula": "G[0,630] ((theta < 14.2) U[30,630])"} |
| 1 | W7123348934:F3:D1 | `G[0,inf] (x_1 < 2)` | `G[0,inf] (x_1 < 2.0)` | equivalent | equivalent | yes | {"formula": "G[0,inf] (x_1 < 2.0)"} |
| 1 | W7140135260:F1:D1 | `G[600,700] (x <= 200)` | `(G[t, t+600] ! (blood_sugar > 200)) U (G[t, t+700] ! (blood_sugar > 200))` | unparseable | - | no | {"formula": "(G[t, t+600] ! (blood_sugar > 200)) U (G[t, t+700] ! (blood_sugar > 200))"}   |
| 1 | W7167737389:F2:D1 | `F[0,10] (x < 10)` | `(F[0,10] (!x >= 10))` | equivalent | equivalent | yes | {"formula": "(F[0,10] (!x >= 10))"} |
| 1 | arxiv_1606.06355:F1:D3 | `G[0,4) psi` | `(G[0,4] (position_x >= -1 && position_x <= 1 && position_y >= -1 && position_y <= 1))` | different | sat_skipped | no | {"formula": "(G[0,4] (position_x >= -1 && position_x <= 1 && position_y >= -1 && position_y <= 1))"} |
| 1 | arxiv_1606.06355:F3:D1 | `G[0,4) psi` | `(G[0,4] (position_x >= -1 && position_x <= 1 && position_y >= -1 && position_y <= 1))` | different | sat_skipped | no | {"formula": "(G[0,4] (position_x >= -1 && position_x <= 1 && position_y >= -1 && position_y <= 1))"} |
| 1 | arxiv_2411.00117:F3:D1 | `true U[5,5] a` | `(F[0,5] !a) && (F[5,inf] a)` | different | incomparable | no | {"formula": "(F[0,5] !a) && (F[5,inf] a)"} |
| 1 | arxiv_2512.06973:F10:D1 | `F[2,5] Reg_2` | - | unparseable | - | no | The description is incomplete. It appears to be a fragment and does not provide a full requirement or condition. Without additional context, it is not possible to translate it into a Signal Temporal Logic (STL) formula. |
| 1 | arxiv_2609.34270:F1:D1 | `F[0,30] p_goal` | `(F[0,30] goal_reached)` | renamed | equivalent | yes | {"formula": "(F[0,30] goal_reached)"} |
| 1 | arxiv_cs_0702120:F1:D1 | `F[3,4] varphi` | `(F[0,3] varphi) U[3,4] (F[0,inf] varphi)` | different | incomparable | no | {"formula": "(F[0,3] varphi) U[3,4] (F[0,inf] varphi)"} |
| 2 | W1511164163:F5:D1 | `G[90,200] ((82 < V_R) && (V_R < 88))` | `(F[90,200] (repressors_fraction >= 82) && (repressors_fraction <= 88))` | different | incomparable | no | {"formula": "(F[90,200] (repressors_fraction >= 82) && (repressors_fraction <= 88))"} |
| 2 | W2221585980:F13:D1 | `F[0,30] G[0,10] (speed > 100)` | `(F[0,30] (speed > 100)) U[0,10] (speed > 100)` | different | incomparable | no | {"formula": "(F[0,30] (speed > 100)) U[0,10] (speed > 100)"} |
| 2 | W2233433391:F2:D1 | `G[0,inf] F[0,10] green` | `(F[0,inf] green) U[0,inf] (G[0,10] !green)` | different | incomparable | no | {"formula": "(F[0,inf] green) U[0,inf] (G[0,10] !green)"} |
| 2 | W2470448410:F6:D1 | `G[0,inf] (phi -> psi)` | `(battery_state < low_threshold) -> (altitude < low_altitude U[0,inf])` | unparseable | - | no | {"formula": "(battery_state < low_threshold) -> (altitude < low_altitude U[0,inf])"} |
| 2 | W2470448410:F6:D2 | `G[0,inf] (phi -> psi)` | `(quadrotor_altitude > threshold) -> (F[0,inf] sufficient_battery_reserve)` | different | sat_skipped | no | {"formula": "(quadrotor_altitude > threshold) -> (F[0,inf] sufficient_battery_reserve)"} |
| 2 | W2531762107:P9:D1 | `G[0,tau_1) F[0,tau_2) phi_t1` | `(F[0,tau_1] phi_t1) U[0,inf] (G[0,tau_2] phi_t1)` | different | stronger | no | {"formula": "(F[0,tau_1] phi_t1) U[0,inf] (G[0,tau_2] phi_t1)"} |
| 2 | W2941720440:F3:D1 | `F[0,5] G[0,10] (sigma_1 > 0)` | `(F[0,5] sigma_1 > 0) && (G[0,10] sigma_1 > 0)` | different | stronger | no | {"formula": "(F[0,5] sigma_1 > 0) && (G[0,10] sigma_1 > 0)"}   |
| 2 | W2962741219:F4:D1 | `F[0,1] G[0,2] (x > 1)` | `(F[0,1] t_1) U[t_1, t_1 + 2] (x > 1)` | unparseable | - | no | {"formula": "(F[0,1] t_1) U[t_1, t_1 + 2] (x > 1)"} |
| 2 | W3008764564:F16:D1 | `G[0,inf] (g_1 U[0,inf] a_1_g)` | `(traffic_light_1_green U[0,inf] (traffic_light_1_amber \|\| traffic_light_1_red))` | different | sat_skipped | no | {"formula": "(traffic_light_1_green U[0,inf] (traffic_light_1_amber \|\| traffic_light_1_red))"} |
| 2 | W3024720992:P1:D1 | `G[0,tau] ((x > c_1) && (y < c_2))` | `(G[0,tau] (x > c_1) && (G[0,tau] (y < c_2)))` | equivalent | equivalent | yes | {"formula": "(G[0,tau] (x > c_1) && (G[0,tau] (y < c_2)))"} |
| 2 | W3181989132:F13:D1 | `F[0,2] G[0,8] (\|x\| < 0.3)` | `(F[0,2] (x_t >= -0.3 && x_t <= 0.3)) U[0,8] (x_t >= -0.3 && x_t <= 0.3)` | different | weaker | no | {"formula": "(F[0,2] (x_t >= -0.3 && x_t <= 0.3)) U[0,8] (x_t >= -0.3 && x_t <= 0.3)"} |
| 2 | W4386889431:F27:D1 | `G[30,35] ((87 <= pressure) && (pressure <= 87.5))` | `(G[30,35] ((pressure >= 87.5) && (pressure <= 87)))` | different | stronger | no | {"formula": "(G[30,35] ((pressure >= 87.5) && (pressure <= 87)))"} |
| 2 | W4391020624:F7:D1 | `F[20,42] G[0,3] gamma_C` | `(F[20,45] CHANGER) U[0,3] (G[0,inf] CHANGER)` | different | stronger | no | {"formula": "(F[20,45] CHANGER) U[0,3] (G[0,inf] CHANGER)"} |
| 2 | W4404278136:F6:D1 | `G[0,20] !b` | `(!F[0,0.02] b))` | unparseable | - | no | {"formula": "(!F[0,0.02] b))"} |
| 2 | arxiv_2207.00627:F20:D1 | `F[0,20] (lampOn \|\| fireOn)` | `(F[0,20] lamp_on) \|\| (F[0,20] fire_on)` | renamed | equivalent | yes | {"formula": "(F[0,20] lamp_on) \|\| (F[0,20] fire_on)"} |
| 2 | arxiv_2304.03849:F1:D1 | `!(true U[0,2] (\|s\| > 2))` | `G[t,t+2] (\|s(t')\| <= 2)` | unparseable | - | no | {"formula": "G[t,t+2] (\|s(t')\| <= 2)"} |
| 2 | arxiv_2601.13743:F2:D1 | `G[0,30] ((speed < 90) && (RPM < 4000))` | `G[0,30] ((speed < 90) && (RPM < 4000))` | equivalent | equivalent | yes | {"formula": "G[0,30] ((speed < 90) && (RPM < 4000))"} |
| 2 | arxiv_2603.06947:F1:D1 | `F[0,10] G[0,5] (S >= alpha)` | `(F[0,10] (E[t] ((S >= alpha) U[t,t+5] (S >= alpha))))` | unparseable | - | no | {"formula": "(F[0,10] (E[t] ((S >= alpha) U[t,t+5] (S >= alpha))))"} |
| 2 | arxiv_2604.12092:F1:D1 | `F[0,10] G[0,2] (y >= 5)` | `(F[0,11] (y >= 5)) && (G[0,3] (y >= 5))` | different | stronger | no | {"formula": "(F[0,11] (y >= 5)) && (G[0,3] (y >= 5))"} |
| 2 | arxiv_2604.14440:F3:D1 | `F[100,200] G[0,300] (x < 0)` | `(F[100,200] (G[100,100+300] (x < 0))))` | unparseable | - | no | {"formula": "(F[100,200] (G[100,100+300] (x < 0))))"} |
| 2 | arxiv_2607.18731:F1:D1 | `G[55,75] !Danger_Zone` | `(F[55,75] !varphi_4_danger_zone)` | different | weaker | no | {"formula": "(F[55,75] !varphi_4_danger_zone)"} |
| 2 | arxiv_2609.33287:F11:D1 | `G[0,2] (at_zone -> planner_active)` | `(G[0,2] (vehicle_at_parking_approach_zone & active)) -> (G[0,2] planner_active))` | unparseable | - | no | {"formula": "(G[0,2] (vehicle_at_parking_approach_zone & active)) -> (G[0,2] planner_active))"} |
| 2 | arxiv_2609.33287:F12:D1 | `F[0,2] (at_zone -> planner_active)` | `(F[0,2] (vehicle_at_parking_approach_zone & active & !triggered)) -> (parking_planner_active)` | different | sat_skipped | no | {"formula": "(F[0,2] (vehicle_at_parking_approach_zone & active & !triggered)) -> (parking_planner_active)"} |
| 2 | arxiv_2609.33287:F7:D1 | `G[0,inf] (service_brake && parking_brake)` | `(service_brake) U[0,inf] (spring_applied_parking_brake) && (service_brake) U[0,inf] (spring_applied_parking_brake)` | different | weaker | no | {"formula": "(service_brake) U[0,inf] (spring_applied_parking_brake) && (service_brake) U[0,inf] (spring_applied_parking_brake)"}   |
| 2 | arxiv_2609.33287:F8:D1 | `G[0,inf] (service_brake && parking_brake)` | `(service_brake) U[0,inf] (spring_applied_parking_brake) && (service_brake) U[0,inf] (spring_applied_parking_brake)` | different | weaker | no | {"formula": "(service_brake) U[0,inf] (spring_applied_parking_brake) && (service_brake) U[0,inf] (spring_applied_parking_brake)"}   |
| 3 | W1511164163:P1:D1 | `F[0,T] G[0,T_1] F[0,T_2] (X_i >= th_high)` | `(G[0,T] (G[0,T_1] stabilises)) && (F[0,T] (F[0,T_2] (X_i >= th_high))))` | unparseable | - | no | {"formula": "(G[0,T] (G[0,T_1] stabilises)) && (F[0,T] (F[0,T_2] (X_i >= th_high))))"} |
| 3 | W1935692274:F1:D1 | `(G[0,2] mu_1) && (F[0,3] mu_2)` | `(G[0,2] mu_1) && (F[0,3] mu_2)` | equivalent | equivalent | yes | {"formula": "(G[0,2] mu_1) && (F[0,3] mu_2)"} |
| 3 | W2221585980:F17:D1 | `(F[0,40] (speed > 100)) -> (F[0,30] (rpm > 3000))` | `(F[0,40] (speed > 100)) -> (F[0,30] (engine_speed > 3000))` | renamed | equivalent | yes | {"formula": "(F[0,40] (speed > 100)) -> (F[0,30] (engine_speed > 3000))"} |
| 3 | W2221585980:F5:D1 | `G[0,40] ((dist < d) -> (G[0,20] (v < v_max)))` | - | unparseable | - | no | {"formula": "((distance_to_target < d) -> (F[0,20] (speed <= v_max)))}"   Note: The phrase "for then next 20 seconds" is interpreted as "for the next 20 seconds after now", hence the use of F[0,20]. The "assuming that the operation time is 40 seconds" is not part of the requirement to be enforced an |
| 3 | W2221585980:F8:D1 | `G[0,5] ((speed > 100) -> (G[0,5] (rpm > 4000)))` | `(F[0,5] (speed > 100)) -> (U[t, t+5] (engine_rpm > 4000))` | unparseable | - | no | {"formula": "(F[0,5] (speed > 100)) -> (U[t, t+5] (engine_rpm > 4000))"} |
| 3 | W2233433391:F4:D1 | `G[0,inf] F[0,5] (green && red)` | `(F[0,inf] (visit_1_green && visit_2_red) \|\| F[0,inf] (!visit_1_green && !visit_2_red)) && (G[0,5] (!visit_1_green \|\| !visit_2_red))` | different | incomparable | no | {"formula": "(F[0,inf] (visit_1_green && visit_2_red) \|\| F[0,inf] (!visit_1_green && !visit_2_red)) && (G[0,5] (!visit_1_green \|\| !visit_2_red))"} |
| 3 | W2549790574:F36:D1 | `G[0,30] ((speed > 100) -> (G[0,40] (rpm > 4000)))` | `(F[0,30] (speed > 100)) -> G[t, t+40] (engine_rpm > 4000)` | unparseable | - | no | {"formula": "(F[0,30] (speed > 100)) -> G[t, t+40] (engine_rpm > 4000)"} |
| 3 | W2571592482:F5:D1 | `!F[0,100] G[0,1] (FuelFlowRate == 0)` | `(! (F[0,1] (fuel_flow_rate = 0)) U[0,100] (fuel_flow_rate != 0))` | unparseable | - | no | {"formula": "(! (F[0,1] (fuel_flow_rate = 0)) U[0,100] (fuel_flow_rate != 0))"} |
| 3 | W2626784874:P4:D1 | `(G[t_1,t_2] varphi_1) && (F[t_2,t_3] varphi_2)` | `(G[t_1,t_2] varphi_1) && (F[t_2,t_3] varphi_2) -> varphi_3` | different | sat_skipped | no | {"formula": "(G[t_1,t_2] varphi_1) && (F[t_2,t_3] varphi_2) -> varphi_3"} |
| 3 | W2724829812:F9:D1 | `F[0,inf] (on && (F(0,5] on))` | `(F[0,inf] on) && (F[0,5] on && on != on_after)` | different | sat_skipped | no | {"formula": "(F[0,inf] on) && (F[0,5] on && on != on_after)"}   |
| 3 | W2965407852:F3:D1 | `G[0,inf] ((y <= -10) -> (F[0,2] (y >= 10)))` | `(y < -10) -> (F[0,2] (y > 10))` | near | - | yes | {"formula": "(y < -10) -> (F[0,2] (y > 10))"} |
| 3 | W2972234768:F2:D1 | `(G[0,30] (RPM <= 4000)) && (G[0,30] (Speed <= 100))` | `(RPM < 4000) G[0,30] && (Speed < 100) G[0,30]` | unparseable | - | no | {"formula": "(RPM < 4000) G[0,30] && (Speed < 100) G[0,30]"} |
| 3 | W3046650501:F12:D1 | `F[0,inf] G[0,1] ((s > 0.4) && (s < 0.6))` | `(phi) U[0,1] (s > 0.4 && s < 0.6) && G[0,inf] (training_uses_short_term_behaviors)` | different | sat_skipped | no | {"formula": "(phi) U[0,1] (s > 0.4 && s < 0.6) && G[0,inf] (training_uses_short_term_behaviors)"} |
| 3 | W3166517978:F1:D1 | `G[0,inf] (p -> (true U[0,5] q))` | `(p) -> (F[0,5] q)` | near | - | yes | {"formula": "(p) -> (F[0,5] q)"} |
| 3 | W3206558114:F2:D1 | `G[0,inf] !((d_h < 500) && (d_v < 100))` | `G[0,inf] (!((d_h < 500) && (d_v < 100)))` | equivalent | equivalent | yes | {"formula": "G[0,inf] (!((d_h < 500) && (d_v < 100)))"} |
| 3 | W4290087497:F2:D1 | `G[2,4] ((x_0 - x_1 >= 4) -> (F[3,10] (x_0 - x_1 <= -3)))` | `(F[2,4] ((x0 - x1 >= 4) -> (F[3,13] (x0 - x1 <= -3))))` | different | weaker | no | {"formula": "(F[2,4] ((x0 - x1 >= 4) -> (F[3,13] (x0 - x1 <= -3))))"} |
| 3 | W4293399542:F16:D1 | `F[0,inf] G[0,inf] !b` | `(F[0,inf] b) -> (!F[0,inf] b))` | unparseable | - | no | {"formula": "(F[0,inf] b) -> (!F[0,inf] b))"} |
| 3 | W4311273059:F1:D1 | `(G[0,10] (PACE_COUNT <= 15)) && (F[0,10] (PACE_COUNT >= 8))` | `(F[0,10] (PACE COUNT) < 15) && (F[0,inf] (PACE COUNT) > 8)` | unparseable | - | no | {"formula": "(F[0,10] (PACE COUNT) < 15) && (F[0,inf] (PACE COUNT) > 8)"} |
| 3 | W4312828861:F1:D1 | `F[10,20] ((G[0,5] (x >= 0)) U[0,inf] (y <= 0))` | - | unparseable | - | no | {"formula": "(F[10-\SI{20}{s},10-\SI{20}{s}+\SI{5}{s}] (x > 0)) && (F[10-\SI{20}{s}+\SI{5}{s},inf] (y < 0))"}   Note: The interval [10--20 s, 10--20 s + 5 s] is interpreted as [10 - 20 s, 5 s], which is a negative start time. In STL, this is allowed but represents a time window in the past relative  |
| 3 | W4362469730:F5:D1 | `F[0,6] ((x_3 <= 10) && (x_4 <= 10) && (x_5 <= 10))` | `(F[0,6] ((link_3_vehicles < 10) \|\| (link_4_vehicles < 10) \|\| (link_5_vehicles < 10)))` | different | incomparable | no | {"formula": "(F[0,6] ((link_3_vehicles < 10) \|\| (link_4_vehicles < 10) \|\| (link_5_vehicles < 10)))"} |
| 3 | W4403799341:P3:D1 | `G[0,inf] (P -> (G[0,k] Q))` | `(P -> (F[0,k] Q))` | different | weaker | no | {"formula": "(P -> (F[0,k] Q))"} |
| 3 | W4412953666:F16:D1 | `G[0,inf] (ReqNewGear -> (F[150,1205] NewGear))` | `(F[0,150/1000] gear_change_requested) -> (G[0,1205/1000] gear_in_1205ms)` | unparseable | - | no | {"formula": "(F[0,150/1000] gear_change_requested) -> (G[0,1205/1000] gear_in_1205ms)"}   |
| 3 | arxiv_2305.09116:P5:D1 | `(G[a,b] varphi_1) && (F[b,c] varphi_2)` | `(varphi_1 G[a,b] true) && (varphi_2 F[b,c] true)` | unparseable | - | no | {"formula": "(varphi_1 G[a,b] true) && (varphi_2 F[b,c] true)"} |
| 3 | arxiv_2604.24540:F2:D1 | `G[0,inf] (ControlLoopStart -> (F[0,12] ControlLoopFinish))` | `(F[0,0.012] ControlLoopFinish) U (ControlLoopStart -> ControlLoopFinish)` | unparseable | - | no | {"formula": "(F[0,0.012] ControlLoopFinish) U (ControlLoopStart -> ControlLoopFinish)"}   |
| 3 | arxiv_2604.24540:F2:D2 | `G[0,inf] (ControlLoopStart -> (F[0,12] ControlLoopFinish))` | `(p -> F[0,0.012] q))` | unparseable | - | no | {"formula": "(p -> F[0,0.012] q))"} |
| 4+ | W2531762107:P3:D1 | `(G[0,tau_1) p_region1) && (F[tau_2,tau_3) (p_region2 && (F[tau_4,tau_5) p_region1)))` | `(in_region_1 U[0,tau_1] && (F[tau_2,tau_3] in_region_2) && (F[tau_4,tau_5] in_region_1) && (F[tau_3,tau_4] true)))` | unparseable | - | no | {"formula": "(in_region_1 U[0,tau_1] && (F[tau_2,tau_3] in_region_2) && (F[tau_4,tau_5] in_region_1) && (F[tau_3,tau_4] true)))"} |
| 4+ | W2965407852:P4:D1 | `G[0,inf] ((W_i_s && !D_i_s) -> (F[0,t_1] (D_i_s \|\| !W_i_s)))` | `(visible_i && !detected_by_s(i,t) U[0,t_1] (detected_by_s(i,t) \|\| !visible_i))` | unparseable | - | no | {"formula": "(visible_i && !detected_by_s(i,t) U[0,t_1] (detected_by_s(i,t) \|\| !visible_i))"} |
| 4+ | W3007704824:F1:D1 | `G[0,inf] (alarm -> ((F[0,10] allclear) \|\| (F[10,10] shutdown)))` | `(alarm -> (F[0,10] shutdown) \|\| (F[0,10] all_clear))` | different | weaker | no | {"formula": "(alarm -> (F[0,10] shutdown) \|\| (F[0,10] all_clear))"} |
| 4+ | W3008764564:F22:D1 | `G[0,inf] ((detect && !g_1) -> (F[0,3] g_1))` | `((car_detection_R1 && !traffic_light_green) -> (F[0,3] traffic_light_green))` | near | - | yes | {"formula": "((car_detection_R1 && !traffic_light_green) -> (F[0,3] traffic_light_green))"} |
| 4+ | W3008764564:P1:D1 | `G[0,inf] (searching -> (F[1,T_s] !searching))` | `(searching -> F[0,T_search_max] !searching)` | different | weaker | no | {"formula": "(searching -> F[0,T_search_max] !searching)"} |
| 4+ | W3046650501:F8:D1 | `(F[0,inf] G[0,5] inside_B1) && (G[0,inf] !inside_B3) && (G[0,inf] !inside_C)` | `(F[0,inf] (B1_in) U[0,5] G[0,inf] B1_in) && (!F[0,inf] (B3_in) && !F[0,inf] (C_in))` | different | stronger | no | {"formula": "(F[0,inf] (B1_in) U[0,5] G[0,inf] B1_in) && (!F[0,inf] (B3_in) && !F[0,inf] (C_in))"} |
| 4+ | W4312994663:F4:D1 | `(F[0,inf] varphi_L_1) && (G[12,17] !varphi_L_2) && (F[0,inf] varphi_L_3) && (F[8,12] varphi_L_4)` | `(F[0,inf] ((x_eff_in L_1) \|\| (x_eff_in L_3))) && (!((F[12,17] x_eff_in L_2))) && (F[8,12] x_eff_in L_4))` | unparseable | - | no | {"formula": "(F[0,inf] ((x_eff_in L_1) \|\| (x_eff_in L_3))) && (!((F[12,17] x_eff_in L_2))) && (F[8,12] x_eff_in L_4))"} |
| 4+ | W4388964848:P8:D1 | `!mu_st -> (F[0,tau_tr] G[0,tau_st] mu_st)` | `(!mu_st) -> (F[0,tau_tr] (mu_st U[0,tau_st] true))` | different | weaker | no | {"formula": "(!mu_st) -> (F[0,tau_tr] (mu_st U[0,tau_st] true))"} |
| 4+ | W4389115883:F3:D1 | `(F[0,5] p) -> (G[6,15] !p)` | `(bad_event U[0,5] bad_event) -> G[6,15] !bad_event` | different | weaker | no | {"formula": "(bad_event U[0,5] bad_event) -> G[6,15] !bad_event"} |
| 4+ | W4391021338:F7:D1 | `(F[0,6] A_1) && (G[14,15] A_2) && (F[22,25] A_3)` | `(F[0,6] in_A_1) && (G[7,7.5] in_A_2) && (F[11,12.5] in_A_3)` | unparseable | - | no | {"formula": "(F[0,6] in_A_1) && (G[7,7.5] in_A_2) && (F[11,12.5] in_A_3)"}   |
| 4+ | W4404706362:F2:D1 | `(G[0,1] !b) && (G[0,inf] (a -> (G[0,10] !b)))` | `(!b U[0,1]) && (!((a U[0,10] b))` | unparseable | - | no | {"formula": "(!b U[0,1]) && (!((a U[0,10] b))"}   |
| 4+ | W4406233973:F1:D1 | `(F[0,5] G[58,66] (x >= 0.05)) && (G[14,31] (x < 0.3)) && (G[45,52] (x < 0.04))` | `(F[0,5] (signal >= 0.05)) && (G[58,66] (signal >= 0.05) && G[58,66] (signal <= 0.3)) && (G[14,31] (signal < 0.3) && G[45,52] (signal < 0.04))` | different | stronger | no | {"formula": "(F[0,5] (signal >= 0.05)) && (G[58,66] (signal >= 0.05) && G[58,66] (signal <= 0.3)) && (G[14,31] (signal < 0.3) && G[45,52] (signal < 0.04))"}   |
| 4+ | W4413521524:F14:D1 | `(G[4,6] (x_1 >= 9)) && (F[10,12] (x_1 <= -10)) && (G[16,18] (x_1 <= -12)) && (F[22,24] (x_1 >= 13)) && (G[28,30] (x_1 <= -15))` | `(F[4,6] (\|x1 - 9\| > position_of_mass)) && (F[10,inf] (x1 <= -10)) && (F[16,18] (x1 <= -12)) && (F[22,24] (\|x1 - 13\| > position_of_mass)) && (G[18,20] (x1 <= -15))` | different | sat_skipped | no | {"formula": "(F[4,6] (\|x1 - 9\| > position_of_mass)) && (F[10,inf] (x1 <= -10)) && (F[16,18] (x1 <= -12)) && (F[22,24] (\|x1 - 13\| > position_of_mass)) && (G[18,20] (x1 <= -15))"} |
| 4+ | arxiv_1606.06355:F6:D1 | `G[0,inf] ((F[0,40) psi_A) && (F[0,40) psi_B) && (F[0,40) psi_C))` | `(F[0,40] (in_A \|\| in_B \|\| in_C)) U[0,inf] (F[0,40] (in_A \|\| in_B \|\| in_C))` | different | weaker | no | {"formula": "(F[0,40] (in_A \|\| in_B \|\| in_C)) U[0,inf] (F[0,40] (in_A \|\| in_B \|\| in_C))"}   |
| 4+ | arxiv_2304.14886:F4:D1 | `(G[0,100] !((x - p_x < 1) && (x - p_x > -1) && (y - p_y < 1) && (y - p_y > -1))) && (F[90,100] ((x - 0 < 0.1) && (x - 0 > -0.1) && (y - 0 < 0.1) && (y - 0 > -0.1)))` | `(G[0,100] (!((dist_x < 1) && (dist_y < 1))) && (F[T-10,T] (dist_origin <= 0.1)))` | unparseable | - | no | {"formula": "(G[0,100] (!((dist_x < 1) && (dist_y < 1))) && (F[T-10,T] (dist_origin <= 0.1)))"} |
