# Luciole-1B-Instruct-1.1 on the test set

Each description of the test set (step 10) given to the model with the round trip's prompt; the answer compared with the dataset's formula by the comparator, then stlsat (`src/evaluation/evaluate.py`). Correct: equivalent, renamed or near, or the same meaning for stlsat. Mean over complexities: the plain mean of the four accuracies, each counting the same. Strict format: the answer is the JSON alone (generation stops when the JSON is closed, so only text before it counts against).

Generation: backend transformers, dtype float32, decoding greedy, max_new_tokens 256.

## Test

| Complexity | Correct | Answer in strict format | No formula found | Formula stlgen can't read |
|---|---|---|---|---|
| 1 | 5/30 (17%) | 30/30 (100%) | 0 | 17 |
| 2 | 0/25 (0%) | 23/25 (92%) | 2 | 19 |
| 3 | 0/25 (0%) | 24/25 (96%) | 1 | 23 |
| 4+ | 0/15 (0%) | 14/15 (93%) | 1 | 14 |
| all | 5/95 (5%) | 91/95 (96%) | 4 | 73 |

Mean over complexities: **4.2%**.

| Complexity | equivalent | renamed | near | different | unparseable | of the different, same meaning for stlsat |
|---|---|---|---|---|---|---|
| 1 | 3 | 0 | 2 | 8 | 17 | 0 |
| 2 | 0 | 0 | 0 | 4 | 21 | 0 |
| 3 | 0 | 0 | 0 | 1 | 24 | 0 |
| 4+ | 0 | 0 | 0 | 0 | 15 | 0 |

Generic domain: 2/43 (5%); specific: 3/52 (6%).

## Paraphrases

| Complexity | Correct | Answer in strict format | No formula found | Formula stlgen can't read |
|---|---|---|---|---|
| 1 | 24/176 (14%) | 172/176 (98%) | 4 | 101 |
| 2 | 11/139 (8%) | 133/139 (96%) | 6 | 97 |
| 3 | 3/141 (2%) | 134/141 (95%) | 7 | 108 |
| 4+ | 0/88 (0%) | 76/88 (86%) | 12 | 71 |
| all | 38/544 (7%) | 515/544 (95%) | 29 | 377 |

Mean over complexities: **5.9%**.

| Complexity | equivalent | renamed | near | different | unparseable | of the different, same meaning for stlsat |
|---|---|---|---|---|---|---|
| 1 | 14 | 1 | 6 | 50 | 105 | 3 |
| 2 | 8 | 3 | 0 | 25 | 103 | 0 |
| 3 | 0 | 0 | 3 | 23 | 115 | 0 |
| 4+ | 0 | 0 | 0 | 5 | 83 | 0 |

Generic domain: 18/244 (7%); specific: 20/300 (7%).

Per original description (95): every paraphrase correct 0, none 79, some 16.

## The answers (test)

| Complexity | id | dataset's formula | model's formula | level | stlsat | correct | answer as written |
|---|---|---|---|---|---|---|---|
| 1 | W1991698050:F2:D1 | `F[1,2) (q_1 > 0.4)` | `G[1,2] (iff (exists t: (1 <= t < 2) && (q1(t) > 0.4))) (q1(t) > 0)` | unparseable | - | no | {"formula": "G[1,2] (iff (exists t: (1 <= t < 2) && (q1(t) > 0.4))) (q1(t) > 0)"} |
| 1 | W2048178754:F1:D1 | `F[0,1) varphi` | `varphi U[1,1]` | unparseable | - | no | {"formula": "varphi U[1,1]"} |
| 1 | W2280377303:F1:D1 | `F[3,4] varphi` | `varphi R[3,4]` | unparseable | - | no | {"formula": "varphi R[3,4]"} |
| 1 | W2797213222:F2:D1 | `G[2,inf] (x >= 10)` | `G[2,inf] (x > 10)` | near | - | yes | {"formula": "G[2,inf] (x > 10)"} |
| 1 | W2952283602:F1:D1 | `a U[0,2) b` | `G[1] ((b < 2 && string_of_letters(a) == 'b') -> (G[string_length(a)-1, string_length(a)+1] b_stamp_before_b))` | unparseable | - | no | {"formula": "G[1] ((b < 2 && string_of_letters(a) == 'b') -> (G[string_length(a)-1, string_length(a)+1] b_stamp_before_b))"} |
| 1 | W2956034981:F2:D1 | `F[1,2) (x_1 > 0.4)` | `∃t G[1,2] (x1(t) > 0.4)` | unparseable | - | no | {"formula": "∃t G[1,2] (x1(t) > 0.4)"} |
| 1 | W2962741219:P1:D1 | `G[0,tau] (x < pi)` | `G[0,tau] (x < pi)` | equivalent | equivalent | yes | {"formula": "G[0,tau] (x < pi)"} |
| 1 | W2965407852:F2:D1 | `G[2,inf] (y >= 10)` | `G[2,2+tau] (y > 10)` | unparseable | - | no | {"formula": "G[2,2+tau] (y > 10)"} |
| 1 | W3010683210:F1:D1 | `G[0,5] (x > 20)` | `G[0,5] (for all x in G[0,5] (x > 20))` | unparseable | - | no | {"formula": "G[0,5] (for all x in G[0,5] (x > 20))"} |
| 1 | W3010683210:F3:D1 | `(x == 1) U[0,5] (y > 10)` | `G[0,5] ((!y > 10) && (t < ̄t)) U[0,t_1] (x = 1)` | unparseable | - | no | {"formula": "G[0,5] ((!y > 10) && (t < ̄t)) U[0,t_1] (x = 1)"} |
| 1 | W3199845923:F1:D1 | `F[0,5] (r_x >= 3)` | `F[5,inf] r_x >= 3.0` | different | incomparable | no | {"formula": "F[5,inf] r_x >= 3.0"} |
| 1 | W4287819372:F1:D1 | `(sigma_1 > 5) U[0,10] (sigma_2 < 0.2)` | `G[5,10] ((velocity > 5) -> (F[0,10] battery_low_condition)) && (G[0,0.2] (velocity < battery_level))` | unparseable | - | no | {"formula": "G[5,10] ((velocity > 5) -> (F[0,10] battery_low_condition)) && (G[0,0.2] (velocity < battery_level))"} |
| 1 | W4312994663:F1:D1 | `F[0,5] varphi_B` | `G[5] (F[0,5] in_B)` | unparseable | - | no | {"formula": "G[5] (F[0,5] in_B)"} |
| 1 | W4318812138:F1:D1 | `F[3,4] pi` | `G[3,4] (pi: true)` | unparseable | - | no | {"formula": "G[3,4] (pi: true)"} |
| 1 | W4362469730:F3:D1 | `F[0,6] (x_4 <= 10)` | `U[6-] (count_v[4] < 10)` | unparseable | - | no | {"formula": "U[6-] (count_v[4] < 10)"} |
| 1 | W4386889431:F26:D1 | `G[0,15] (altitude > 0)` | `G[0,15] ((altitude > 0))` | equivalent | equivalent | yes | {"formula": "G[0,15] ((altitude > 0))"} |
| 1 | W4386889431:F30:D1 | `F[0,10] (x < 5)` | `G[0,10] (x < 5)` | different | stronger | no | {"formula": "G[0,10] (x < 5)"} |
| 1 | W4390396230:F7:D1 | `brake U[0,2] no_obstacle` | `G[0,2] (obstacle_in_unsafe_distance < vehicle_position) U[0,1] brake_active` | different | sat_skipped | no | {"formula": "G[0,2] (obstacle_in_unsafe_distance < vehicle_position) U[0,1] brake_active"} |
| 1 | W4402366853:F7:D1 | `F[0,10] (v < 2)` | `G[10,inf] (velocity < 2) U[10,10] (therexists x. G[10,10] velocity_of_car(x) < 2))` | unparseable | - | no | {"formula": "G[10,inf] (velocity < 2) U[10,10] (therexists x. G[10,10] velocity_of_car(x) < 2))"} |
| 1 | W4411552192:F2:D1 | `F[0,200] (speed > 0.5)` | `F[0,200] (speed > 0.5)` | equivalent | equivalent | yes | {"formula": "F[0,200] (speed > 0.5)"} |
| 1 | W4414808100:F4:D1 | `G[30,630] (theta <= 14.2)` | `G[30,630] (theta < 14.2)` | near | - | yes | {"formula": "G[30,630] (theta < 14.2)"} |
| 1 | W7123348934:F3:D1 | `G[0,inf] (x_1 < 2)` | `G[1,-2.0] (x_1 <= 2.0)` | unparseable | - | no | {"formula": "G[1,-2.0] (x_1 <= 2.0)"} |
| 1 | W7140135260:F1:D1 | `G[600,700] (x <= 200)` | `G[600,700] (!((blood_sugar > 200) U[t_low,t_high] (length_of_window > 600) && (length_of_window < 700)))` | different | sat_skipped | no | {"formula": "G[600,700] (!((blood_sugar > 200) U[t_low,t_high] (length_of_window > 600) && (length_of_window < 700)))"} |
| 1 | W7167737389:F2:D1 | `F[0,10] (x < 10)` | `G[now +10s, now +10*T_steps] (x < 10)` | unparseable | - | no | {"formula": "G[now +10s, now +10*T_steps] (x < 10)"} |
| 1 | arxiv_1606.06355:F1:D3 | `G[0,4) psi` | `G[0,4] ((pos_x <= 0 && pos_y <= 0) && (pos_x >= -1 && pos_x <= 1 && pos_y >= -1 && pos_x <= 1 && pos_y <= 1))` | different | sat_skipped | no | {"formula": "G[0,4] ((pos_x <= 0 && pos_y <= 0) && (pos_x >= -1 && pos_x <= 1 && pos_y >= -1 && pos_x <= 1 && pos_y <= 1))"} |
| 1 | arxiv_1606.06355:F3:D1 | `G[0,4) psi` | `G[0,4] ((pos_x <= 0 && pos_y <= 0) && (pos_x >= -1 && pos_x <= 1 && pos_y >= -1 && pos_x <= 1 && pos_y <= 1))` | different | sat_skipped | no | {"formula": "G[0,4] ((pos_x <= 0 && pos_y <= 0) && (pos_x >= -1 && pos_x <= 1 && pos_y >= -1 && pos_x <= 1 && pos_y <= 1))"} |
| 1 | arxiv_2411.00117:F3:D1 | `true U[5,5] a` | `G[5] (event_a -> a_after_5_units)` | unparseable | - | no | {"formula": "G[5] (event_a -> a_after_5_units)"} |
| 1 | arxiv_2512.06973:F10:D1 | `F[2,5] Reg_2` | `G[2,5] (Reg_1 && Reg_2)` | different | sat_skipped | no | {"formula": "G[2,5] (Reg_1 && Reg_2)"} |
| 1 | arxiv_2609.34270:F1:D1 | `F[0,30] p_goal` | `G[30,T_goal] reach_goal` | different | sat_skipped | no | {"formula": "G[30,T_goal] reach_goal"} |
| 1 | arxiv_cs_0702120:F1:D1 | `F[3,4] varphi` | `varphi R[3,4]` | unparseable | - | no | {"formula": "varphi R[3,4]"} |
| 2 | W1511164163:F5:D1 | `G[90,200] ((82 < V_R) && (V_R < 88))` | `F[90,200] (repressors / (1 + const)) R[82 <= (repressors / (1 + c)) < 88]` | unparseable | - | no | {"formula": "F[90,200] (repressors / (1 + const)) R[82 <= (repressors / (1 + c)) < 88]"} |
| 2 | W2221585980:F13:D1 | `F[0,30] G[0,10] (speed > 100)` | `G[t_start1] (speed > 100) U[t_start1+10s, inf] (speed > 0)` | unparseable | - | no | {"formula": "G[t_start1] (speed > 100) U[t_start1+10s, inf] (speed > 0)"} |
| 2 | W2233433391:F2:D1 | `G[0,inf] F[0,10] green` | `G[10,inf] (periodic_visits G[0,10] x_green))` | unparseable | - | no | {"formula": "G[10,inf] (periodic_visits G[0,10] x_green))"} |
| 2 | W2470448410:F6:D1 | `G[0,inf] (phi -> psi)` | - | unparseable | - | no | {"formula": "G[low_battery_state] (battery_state <= quadrotor_low_flight_condition_signal)} |
| 2 | W2470448410:F6:D2 | `G[0,inf] (phi -> psi)` | `G[threshold_t] (Q > 0) U[t_start, inf] (Q_reserve_sufficient_battery)` | unparseable | - | no | {"formula": "G[threshold_t] (Q > 0) U[t_start, inf] (Q_reserve_sufficient_battery)"} |
| 2 | W2531762107:P9:D1 | `G[0,tau_1) F[0,tau_2) phi_t1` | `G[tau_1, tau_1 + tau_2 - 1] (phi_t1 U (tau_2 -1 <= tau_1_index < tau_2))` | unparseable | - | no | {"formula": "G[tau_1, tau_1 + tau_2 - 1] (phi_t1 U (tau_2 -1 <= tau_1_index < tau_2))"} |
| 2 | W2941720440:F3:D1 | `F[0,5] G[0,10] (sigma_1 > 0)` | `G[5, T_final] (sigma_1 > 0) U[T_final+1, T_final+10] (sigma_1 > 0)` | unparseable | - | no | {"formula": "G[5, T_final] (sigma_1 > 0) U[T_final+1, T_final+10] (sigma_1 > 0)"} |
| 2 | W2962741219:F4:D1 | `F[0,1] G[0,2] (x > 1)` | `G[0,1] (exists t_1 (0 <= t_1 <= 1) (F[t_1,t_1+2] x > 1))` | unparseable | - | no | {"formula": "G[0,1] (exists t_1 (0 <= t_1 <= 1) (F[t_1,t_1+2] x > 1))"} |
| 2 | W3008764564:F16:D1 | `G[0,inf] (g_1 U[0,inf] a_1_g)` | `G[t_1] (amber_change_from_green U[t_2,inf] traffic_light_1)` | unparseable | - | no | {"formula": "G[t_1] (amber_change_from_green U[t_2,inf] traffic_light_1)"} |
| 2 | W3024720992:P1:D1 | `G[0,tau] ((x > c_1) && (y < c_2))` | - | unparseable | - | no | {"formula": "G[0,tau] (x > c_1) && (y < c_2)} |
| 2 | W3181989132:F13:D1 | `F[0,2] G[0,8] (\|x\| < 0.3)` | `G[2,8] ((x >= -0.3) && (x <= 0.3))` | different | weaker | no | {"formula": "G[2,8] ((x >= -0.3) && (x <= 0.3))"} |
| 2 | W4386889431:F27:D1 | `G[30,35] ((87 <= pressure) && (pressure <= 87.5))` | `G[87.5,87] (87.5 <= pressure && pressure < 88) && (G[30,35] (pressure <= 87))` | unparseable | - | no | {"formula": "G[87.5,87] (87.5 <= pressure && pressure < 88) && (G[30,35] (pressure <= 87))"} |
| 2 | W4391020624:F7:D1 | `F[20,42] G[0,3] gamma_C` | `G[20,45] (CHANGER U[0,3] charge_continuous)` | different | sat_skipped | no | {"formula": "G[20,45] (CHANGER U[0,3] charge_continuous)"} |
| 2 | W4404278136:F6:D1 | `G[0,20] !b` | `G[20,20_002ms] (b && !b_in_20ms)` | unparseable | - | no | {"formula": "G[20,20_002ms] (b && !b_in_20ms)"} |
| 2 | arxiv_2207.00627:F20:D1 | `F[0,20] (lampOn \|\| fireOn)` | `G[20,60] (lamp_on OR fire_on)` | unparseable | - | no | {"formula": "G[20,60] (lamp_on OR fire_on)"} |
| 2 | arxiv_2304.03849:F1:D1 | `!(true U[0,2] (\|s\| > 2))` | `G[t] (\|s(t')\| <= 2) U[t',t'+2] (\|s(t')\| <= 2))` | unparseable | - | no | {"formula": "G[t] (\|s(t')\| <= 2) U[t',t'+2] (\|s(t')\| <= 2))"} |
| 2 | arxiv_2601.13743:F2:D1 | `G[0,30] ((speed < 90) && (RPM < 4000))` | `G[0,30] (speed < 90) && (RPM < 4000)` | different | weaker | no | {"formula": "G[0,30] (speed < 90) && (RPM < 4000)"} |
| 2 | arxiv_2603.06947:F1:D1 | `F[0,10] G[0,5] (S >= alpha)` | `G[t_low,t_high] (S >= alpha) && (F[t_low,t_high+5] exists t_in_interval_S)` | unparseable | - | no | {"formula": "G[t_low,t_high] (S >= alpha) && (F[t_low,t_high+5] exists t_in_interval_S)"} |
| 2 | arxiv_2604.12092:F1:D1 | `F[0,10] G[0,2] (y >= 5)` | `G[10,11] ((y >= 5) U[0,10] (G[0,3] (y >= 5)))` | different | stronger | no | {"formula": "G[10,11] ((y >= 5) U[0,10] (G[0,3] (y >= 5)))"} |
| 2 | arxiv_2604.14440:F3:D1 | `F[100,200] G[0,300] (x < 0)` | `G[100,200] (step_n U[300] (x < 0 && !(step_n U[0,399])))` | unparseable | - | no | {"formula": "G[100,200] (step_n U[300] (x < 0 && !(step_n U[0,399])))"} |
| 2 | arxiv_2607.18731:F1:D1 | `G[55,75] !Danger_Zone` | `G[55,75] (varphi_4 (danger_zone_A))` | unparseable | - | no | {"formula": "G[55,75] (varphi_4 (danger_zone_A))"}   |
| 2 | arxiv_2609.33287:F11:D1 | `G[0,2] (at_zone -> planner_active)` | `G[0,2] (active (vehicle at parking approach zone)) && (active (parking planner))` | unparseable | - | no | {"formula": "G[0,2] (active (vehicle at parking approach zone)) && (active (parking planner))"} |
| 2 | arxiv_2609.33287:F12:D1 | `F[0,2] (at_zone -> planner_active)` | `G[0,2] (active (vehicle at parking approach zone)) && (active (parking planner))` | unparseable | - | no | {"formula": "G[0,2] (active (vehicle at parking approach zone)) && (active (parking planner))"} |
| 2 | arxiv_2609.33287:F7:D1 | `G[0,inf] (service_brake && parking_brake)` | `G[0,0] (B[0,0] && B[0,0] U[0,0])` | unparseable | - | no | {"formula": "G[0,0] (B[0,0] && B[0,0] U[0,0])"} |
| 2 | arxiv_2609.33287:F8:D1 | `G[0,inf] (service_brake && parking_brake)` | `G[0,0] (B1 ∨ B2)` | unparseable | - | no | {"formula": "G[0,0] (B1 ∨ B2)"} |
| 3 | W1511164163:P1:D1 | `F[0,T] G[0,T_1] F[0,T_2] (X_i >= th_high)` | `F[0,T] G[0,T_1] (F[0,T_2] X_i >= th_high && (X_i >= x_i_high && (x_i_high - x_i) < T_2))` | unparseable | - | no | {"formula": "F[0,T] G[0,T_1] (F[0,T_2] X_i >= th_high && (X_i >= x_i_high && (x_i_high - x_i) < T_2))"}   |
| 3 | W1935692274:F1:D1 | `(G[0,2] mu_1) && (F[0,3] mu_2)` | `G[0,2] mu_1 && (G[0,3] mu_2 U[0,inf])` | unparseable | - | no | {"formula": "G[0,2] mu_1 && (G[0,3] mu_2 U[0,inf])"} |
| 3 | W2221585980:F17:D1 | `(F[0,40] (speed > 100)) -> (F[0,30] (rpm > 3000))` | `G[0,40] ((if (speed_above_100 (within 40s)) (F[30,0] engine_speed_over_3000)) (G[0,30] (engine_speed_below_3000)) && (G[40,0] (speed_above_100)) && (G[0,39] (speed_below_100)))))` | unparseable | - | no | {"formula": "G[0,40] ((if (speed_above_100 (within 40s)) (F[30,0] engine_speed_over_3000)) (G[0,30] (engine_speed_below_3000)) && (G[40,0] (speed_above_100)) && (G[0,39] (speed_below_100)))))"} |
| 3 | W2221585980:F5:D1 | `G[0,40] ((dist < d) -> (G[0,20] (v < v_max)))` | `G[t_start_to_t_start+40] (distance_to_target < d -> (F[t_start+20, t_start+40] speed_max_limit))` | unparseable | - | no | {"formula": "G[t_start_to_t_start+40] (distance_to_target < d -> (F[t_start+20, t_start+40] speed_max_limit))"} |
| 3 | W2221585980:F8:D1 | `G[0,5] ((speed > 100) -> (G[0,5] (rpm > 4000)))` | `G[0,5] ((speed > 100) && (G[0,4] rpm_over_limit)) && (U[4,9] rpm_over_4000)` | unparseable | - | no | {"formula": "G[0,5] ((speed > 100) && (G[0,4] rpm_over_limit)) && (U[4,9] rpm_over_4000)"} |
| 3 | W2233433391:F4:D1 | `G[0,inf] F[0,5] (green && red)` | `G[0,5] (for 1 in {green,red}) U[0,5] (for 2 in {green,red}) && (\|diff_time\| <= 5)` | unparseable | - | no | {"formula": "G[0,5] (for 1 in {green,red}) U[0,5] (for 2 in {green,red}) && (\|diff_time\| <= 5)"} |
| 3 | W2549790574:F36:D1 | `G[0,30] ((speed > 100) -> (G[0,40] (rpm > 4000)))` | `G[0,30] ((speed > 100) -> (U[0,29] rpm_above_limit)) && (U[29,34] rpm_above_4000)` | unparseable | - | no | {"formula": "G[0,30] ((speed > 100) -> (U[0,29] rpm_above_limit)) && (U[29,34] rpm_above_4000)"} |
| 3 | W2571592482:F5:D1 | `!F[0,100] G[0,1] (FuelFlowRate == 0)` | `F[100] (! (fuel_flow_rate == 0) && (G[0,1] < 1) && (G[100,200] < 1))` | unparseable | - | no | {"formula": "F[100] (! (fuel_flow_rate == 0) && (G[0,1] < 1) && (G[100,200] < 1))"} |
| 3 | W2626784874:P4:D1 | `(G[t_1,t_2] varphi_1) && (F[t_2,t_3] varphi_2)` | `varphi_1 R[t_1,t_2] varphi_2 U[t_2,t_3]` | unparseable | - | no | {"formula": "varphi_1 R[t_1,t_2] varphi_2 U[t_2,t_3]"} |
| 3 | W2724829812:F9:D1 | `F[0,inf] (on && (F(0,5] on))` | `G[6] (on_pressed) && (F[0,4] (on_pressed) < G[5])` | unparseable | - | no | {"formula": "G[6] (on_pressed) && (F[0,4] (on_pressed) < G[5])"}   |
| 3 | W2965407852:F3:D1 | `G[0,inf] ((y <= -10) -> (F[0,2] (y >= 10)))` | - | unparseable | - | no | {"formula": "G[now -2] (y < -10) U[2,now +2] (y > 10)} |
| 3 | W2972234768:F2:D1 | `(G[0,30] (RPM <= 4000)) && (G[0,30] (Speed <= 100))` | `G[0,30] (RPM < 4000) && (Speed < 100)` | different | incomparable | no | {"formula": "G[0,30] (RPM < 4000) && (Speed < 100)"} |
| 3 | W3046650501:F12:D1 | `F[0,inf] G[0,1] ((s > 0.4) && (s < 0.6))` | `phi = F G[0,1] ( (s > 0.4 && s < 0.6) && !(s > 1 && s < 1.1) )` | unparseable | - | no | {"formula": "phi = F G[0,1] ( (s > 0.4 && s < 0.6) && !(s > 1 && s < 1.1) )"}   |
| 3 | W3166517978:F1:D1 | `G[0,inf] (p -> (true U[0,5] q))` | `G[all_signals] (p U[all_bound] (q follows in G[5,inf] (all_signals -> (F[all_bound] q)))` | unparseable | - | no | {"formula": "G[all_signals] (p U[all_bound] (q follows in G[5,inf] (all_signals -> (F[all_bound] q)))"}   |
| 3 | W3206558114:F2:D1 | `G[0,inf] !((d_h < 500) && (d_v < 100))` | `∀t G[0,∞] (d_h(t) < 500 && d_v(t) < 100)` | unparseable | - | no | {"formula": "∀t G[0,∞] (d_h(t) < 500 && d_v(t) < 100)"} |
| 3 | W4290087497:F2:D1 | `G[2,4] ((x_0 - x_1 >= 4) -> (F[3,10] (x_0 - x_1 <= -3)))` | `G[2,4] ((x0 - x1 >= 4) U[10-3] (x0 - x1 <= -3))` | unparseable | - | no | {"formula": "G[2,4] ((x0 - x1 >= 4) U[10-3] (x0 - x1 <= -3))"}   |
| 3 | W4293399542:F16:D1 | `F[0,inf] G[0,inf] !b` | `G[now] (∀x (x ≠ b) U ¬(seen_b(x)))` | unparseable | - | no | {"formula": "G[now] (∀x (x ≠ b) U ¬(seen_b(x)))"} |
| 3 | W4311273059:F1:D1 | `(G[0,10] (PACE_COUNT <= 15)) && (F[0,10] (PACE_COUNT >= 8))` | `G[0,10] ((PACE COUNT) < 15 && (PACE COUNT U[0,10] <= F[10,inf-15])) && (PACE COUNT U[10,inf] -> (PACE COUNT > 8))` | unparseable | - | no | {"formula": "G[0,10] ((PACE COUNT) < 15 && (PACE COUNT U[0,10] <= F[10,inf-15])) && (PACE COUNT U[10,inf] -> (PACE COUNT > 8))"} |
| 3 | W4312828861:F1:D1 | `F[10,20] ((G[0,5] (x >= 0)) U[0,inf] (y <= 0))` | `G[10--20s] (x > 0) U[10s < x < 5s < y < 15s) && (y < 0)` | unparseable | - | no | {"formula": "G[10--20s] (x > 0) U[10s < x < 5s < y < 15s) && (y < 0)"} |
| 3 | W4362469730:F5:D1 | `F[0,6] ((x_3 <= 10) && (x_4 <= 10) && (x_5 <= 10))` | `G[3,5] (forall v in links 3 4 5) (v < 10) -> (!((d = 6) U (v eventually_below_10)) false)` | unparseable | - | no | {"formula": "G[3,5] (forall v in links 3 4 5) (v < 10) -> (!((d = 6) U (v eventually_below_10)) false)"} |
| 3 | W4403799341:P3:D1 | `G[0,inf] (P -> (G[0,k] Q))` | `G[P_time_of_become_true] (Q && F[k, P_time_of_become_true - k] p: p holds Q from now until now + k time units after P becomes true)` | unparseable | - | no | {"formula": "G[P_time_of_become_true] (Q && F[k, P_time_of_become_true - k] p: p holds Q from now until now + k time units after P becomes true)"} |
| 3 | W4412953666:F16:D1 | `G[0,inf] (ReqNewGear -> (F[150,1205] NewGear))` | `G[t_shift] (F[t_start,t_end] shift_req -> (G[t_start,t_end] (G[t_start,t_mid] (G[t_mid,t_end] (G[t_end,G[150,1205]] gear_change) U[t_start,t_mid]) U[t_mid,t_end])) U[t_end,t_mid] U[t_mid,t_end] U[t_mid,t_end] U[t_end,G[1205] gear_change)))` | unparseable | - | no | {"formula": "G[t_shift] (F[t_start,t_end] shift_req -> (G[t_start,t_end] (G[t_start,t_mid] (G[t_mid,t_end] (G[t_end,G[150,1205]] gear_change) U[t_start,t_mid]) U[t_mid,t_end])) U[t_end,t_mid] U[t_mid,t_end] U[t_mid,t_end] U[t_end,G[1205] gear_change)))"}   |
| 3 | arxiv_2305.09116:P5:D1 | `(G[a,b] varphi_1) && (F[b,c] varphi_2)` | `G[a] varphi_1 && G[b] varphi_1 && G[c] varphi_2 U[a,b] varphi_1 U[b,c] varphi_2` | unparseable | - | no | {"formula": "G[a] varphi_1 && G[b] varphi_1 && G[c] varphi_2 U[a,b] varphi_1 U[b,c] varphi_2"} |
| 3 | arxiv_2604.24540:F2:D1 | `G[0,inf] (ControlLoopStart -> (F[0,12] ControlLoopFinish))` | `ControlLoopStart U[0,12ms] ControlLoopFinish` | unparseable | - | no | {"formula": "ControlLoopStart U[0,12ms] ControlLoopFinish"} |
| 3 | arxiv_2604.24540:F2:D2 | `G[0,inf] (ControlLoopStart -> (F[0,12] ControlLoopFinish))` | `G[t_1] (p -> (U[t_2-1, t_1] q))` | unparseable | - | no | {"formula": "G[t_1] (p -> (U[t_2-1, t_1] q))"}   |
| 4+ | W2531762107:P3:D1 | `(G[0,tau_1) p_region1) && (F[tau_2,tau_3) (p_region2 && (F[tau_4,tau_5) p_region1)))` | `G[tau_1] ((person in region 1) U[tau_2, tau_3] (person in region 2 && !(person in region 1 && tau < tau_1))) U[tau_4, tau_5 (person in region 1 && tau < tau_2 \|\| tau < tau_3 \|\| tau < tau_4 \|\| tau < tau_5))` | unparseable | - | no | {"formula": "G[tau_1] ((person in region 1) U[tau_2, tau_3] (person in region 2 && !(person in region 1 && tau < tau_1))) U[tau_4, tau_5 (person in region 1 && tau < tau_2 \|\| tau < tau_3 \|\| tau < tau_4 \|\| tau < tau_5))"}   |
| 4+ | W2965407852:P4:D1 | `G[0,inf] ((W_i_s && !D_i_s) -> (F[0,t_1] (D_i_s \|\| !W_i_s)))` | - | unparseable | - | no | {"formula": "G[0,t_1] (forall i (visible_i i) (not (detected_i s))) (exists t (G[0,t_1] (sensor_invisible_i t)))} |
| 4+ | W3007704824:F1:D1 | `G[0,inf] (alarm -> ((F[0,10] allclear) \|\| (F[10,10] shutdown)))` | `G[10] ((alarm -> shutdown) && (!(all_clear_sounded)))` | unparseable | - | no | {"formula": "G[10] ((alarm -> shutdown) && (!(all_clear_sounded)))"} |
| 4+ | W3008764564:F22:D1 | `G[0,inf] ((detect && !g_1) -> (F[0,3] g_1))` | `G[R1,T] (sensor_detected_car) -> (F[T-3] traffic_light_green)` | unparseable | - | no | {"formula": "G[R1,T] (sensor_detected_car) -> (F[T-3] traffic_light_green)"} |
| 4+ | W3008764564:P1:D1 | `G[0,inf] (searching -> (F[1,T_s] !searching))` | `G[now] (searching -> (max_search_time U[0,T_max]))` | unparseable | - | no | {"formula": "G[now] (searching -> (max_search_time U[0,T_max]))"} |
| 4+ | W3046650501:F8:D1 | `(F[0,inf] G[0,5] inside_B1) && (G[0,inf] !inside_B3) && (G[0,inf] !inside_C)` | `G[5] (robot_inside_B1) && (robot_not_in_B3) && (robot_not_in_C) && (robot_not_in_B1) U[0,T_5] (robot_inside_B1) U[T_5+1, T_10] (robot_not_in_B1) U[T_10, T_15] (robot_not_in_B3) U[T_15, T_20] (robot_not_in_C)` | unparseable | - | no | {"formula": "G[5] (robot_inside_B1) && (robot_not_in_B3) && (robot_not_in_C) && (robot_not_in_B1) U[0,T_5] (robot_inside_B1) U[T_5+1, T_10] (robot_not_in_B1) U[T_10, T_15] (robot_not_in_B3) U[T_15, T_20] (robot_not_in_C)"} |
| 4+ | W4312994663:F4:D1 | `(F[0,inf] varphi_L_1) && (G[12,17] !varphi_L_2) && (F[0,inf] varphi_L_3) && (F[8,12] varphi_L_4)` | `G[0,inf] ((robot_end_effector) R[L_1] && (robot_end_effector) R[L_3)) && (robot_end_effector) U[12,17) -> ^ (!(robot_end_effector) L_2 && (robot_end_effector) L_4 && (robot_end_effector) not (F[12,17] in_L_2) && (robot_end_effector) not (F[8,12] in_L_4)))` | unparseable | - | no | {"formula": "G[0,inf] ((robot_end_effector) R[L_1] && (robot_end_effector) R[L_3)) && (robot_end_effector) U[12,17) -> ^ (!(robot_end_effector) L_2 && (robot_end_effector) L_4 && (robot_end_effector) not (F[12,17] in_L_2) && (robot_end_effector) not (F[8,12] in_L_4)))"} |
| 4+ | W4388964848:P8:D1 | `!mu_st -> (F[0,tau_tr] G[0,tau_st] mu_st)` | `G[now] (mu_st ^ mu_not_satisfied -> (U[tau_tr, tau_st] (system_stabilizing_flag)))` | unparseable | - | no | {"formula": "G[now] (mu_st ^ mu_not_satisfied -> (U[tau_tr, tau_st] (system_stabilizing_flag)))"}   |
| 4+ | W4389115883:F3:D1 | `(F[0,5] p) -> (G[6,15] !p)` | `G[5,6-15] (! (G[0,5] (bad_happens_in_step?)) U[0,inf] (nothing_bad_happens))` | unparseable | - | no | {"formula": "G[5,6-15] (! (G[0,5] (bad_happens_in_step?)) U[0,inf] (nothing_bad_happens))"} |
| 4+ | W4391021338:F7:D1 | `(F[0,6] A_1) && (G[14,15] A_2) && (F[22,25] A_3)` | `G[0,3] ((control_objective -> (G[0,6] (visit_A_1) && (x_i < 0 \|\| x_i > 3) && (x_i >= 4 && x_i <= 6) && (!(x_i >= 14 \|\| x_i <= 15))) \|\| (G[14,15] (stay_A_2) && (x_i >= 7.5 && x_i <= 7.75) && (!(x_i >= 22 \|\| x_i <= 25)))) \|\| (G[22,25] (visit_A_3))))` | unparseable | - | no | {"formula": "G[0,3] ((control_objective -> (G[0,6] (visit_A_1) && (x_i < 0 \|\| x_i > 3) && (x_i >= 4 && x_i <= 6) && (!(x_i >= 14 \|\| x_i <= 15))) \|\| (G[14,15] (stay_A_2) && (x_i >= 7.5 && x_i <= 7.75) && (!(x_i >= 22 \|\| x_i <= 25)))) \|\| (G[22,25] (visit_A_3))))"} |
| 4+ | W4404706362:F2:D1 | `(G[0,1] !b) && (G[0,inf] (a -> (G[0,10] !b)))` | `G[0,1] (¬(b_1)) && (∀i=1..10 (¬(a_i b_i)) U[1,∞] (¬(a_i a_{i+1})))` | unparseable | - | no | {"formula": "G[0,1] (¬(b_1)) && (∀i=1..10 (¬(a_i b_i)) U[1,∞] (¬(a_i a_{i+1})))"} |
| 4+ | W4406233973:F1:D1 | `(F[0,5] G[58,66] (x >= 0.05)) && (G[14,31] (x < 0.3)) && (G[45,52] (x < 0.04))` | `G[0,5] (U[0,[0,58)] (>= signal) U[58,66] (>= 0.05)) (U[14,52] (< signal) U[45,inf] (< 0.3)) (U[45,inf] U[52,inf] (<= 0.04))` | unparseable | - | no | {"formula": "G[0,5] (U[0,[0,58)] (>= signal) U[58,66] (>= 0.05)) (U[14,52] (< signal) U[45,inf] (< 0.3)) (U[45,inf] U[52,inf] (<= 0.04))"} |
| 4+ | W4413521524:F14:D1 | `(G[4,6] (x_1 >= 9)) && (F[10,12] (x_1 <= -10)) && (G[16,18] (x_1 <= -12)) && (F[22,24] (x_1 >= 13)) && (G[28,30] (x_1 <= -15))` | `G[4,6] ((mass > (position - x1)) -> ((position >= x1 + inf) && (position <= -x1 - 10)) U[10,12] (F[16,18] x1_ <=_-12) (G[16,18] (position >= x1 + inf) && (position <= -x1 - 15)))` | unparseable | - | no | {"formula": "G[4,6] ((mass > (position - x1)) -> ((position >= x1 + inf) && (position <= -x1 - 10)) U[10,12] (F[16,18] x1_ <=_-12) (G[16,18] (position >= x1 + inf) && (position <= -x1 - 15)))"} |
| 4+ | arxiv_1606.06355:F6:D1 | `G[0,inf] ((F[0,40) psi_A) && (F[0,40) psi_B) && (F[0,40) psi_C))` | `G[40,40+] ((region_A) && (region_B) && (region_C))` | unparseable | - | no | {"formula": "G[40,40+] ((region_A) && (region_B) && (region_C))"} |
| 4+ | arxiv_2304.14886:F4:D1 | `(G[0,100] !((x - p_x < 1) && (x - p_x > -1) && (y - p_y < 1) && (y - p_y > -1))) && (F[90,100] ((x - 0 < 0.1) && (x - 0 > -0.1) && (y - 0 < 0.1) && (y - 0 > -0.1)))` | `G[100] ((p_x * dx + p_y * dy) < 1) && (for_100_steps (robot_ok_ok) && (robot_reach_origin (0.1)))` | unparseable | - | no | {"formula": "G[100] ((p_x * dx + p_y * dy) < 1) && (for_100_steps (robot_ok_ok) && (robot_reach_origin (0.1)))"}   |
