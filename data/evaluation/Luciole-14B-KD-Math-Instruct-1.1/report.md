# Luciole-14B-KD-Math-Instruct-1.1 on the test set

Each description of the test set (step 10) given to the model with the round trip's prompt; the answer compared with the dataset's formula by the comparator, then stlsat (`src/evaluation/evaluate.py`). Correct: equivalent, renamed or near, or the same meaning for stlsat. Mean over complexities: the plain mean of the four accuracies, each counting the same. Strict format: the answer is the JSON alone (generation stops when the JSON is closed, so only text before it counts against).

Generation: backend transformers, dtype bfloat16, decoding greedy, max_new_tokens 256, model_code transformers, device cuda x2 (NVIDIA GeForce RTX 3090).

## Test

| Complexity | Correct | Answer in strict format | No formula found | Formula stlgen can't read |
|---|---|---|---|---|
| 1 | 21/30 (70%) | 29/30 (97%) | 1 | 5 |
| 2 | 5/25 (20%) | 24/25 (96%) | 1 | 8 |
| 3 | 7/25 (28%) | 25/25 (100%) | 0 | 13 |
| 4+ | 3/15 (20%) | 15/15 (100%) | 0 | 9 |
| all | 36/95 (38%) | 93/95 (98%) | 2 | 35 |

Mean over complexities: **34.5%**.

| Complexity | equivalent | renamed | near | different | unparseable | of the different, same meaning for stlsat |
|---|---|---|---|---|---|---|
| 1 | 10 | 3 | 8 | 3 | 6 | 0 |
| 2 | 2 | 2 | 1 | 11 | 9 | 0 |
| 3 | 4 | 1 | 2 | 5 | 13 | 0 |
| 4+ | 0 | 3 | 0 | 3 | 9 | 0 |

Generic domain: 20/43 (47%); specific: 16/52 (31%).

## Paraphrases

| Complexity | Correct | Answer in strict format | No formula found | Formula stlgen can't read |
|---|---|---|---|---|
| 1 | 111/176 (63%) | 174/176 (99%) | 0 | 37 |
| 2 | 51/139 (37%) | 135/139 (97%) | 2 | 52 |
| 3 | 53/141 (38%) | 140/141 (99%) | 0 | 52 |
| 4+ | 15/88 (17%) | 85/88 (97%) | 1 | 43 |
| all | 230/544 (42%) | 534/544 (98%) | 3 | 184 |

Mean over complexities: **38.6%**.

| Complexity | equivalent | renamed | near | different | unparseable | of the different, same meaning for stlsat |
|---|---|---|---|---|---|---|
| 1 | 60 | 22 | 28 | 29 | 37 | 1 |
| 2 | 18 | 29 | 3 | 35 | 54 | 1 |
| 3 | 26 | 11 | 16 | 36 | 52 | 0 |
| 4+ | 0 | 13 | 2 | 29 | 44 | 0 |

Generic domain: 117/244 (48%); specific: 113/300 (38%).

Per original description (95): every paraphrase correct 16, none 34, some 45.

## The answers (test)

| Complexity | id | dataset's formula | model's formula | level | stlsat | correct | answer as written |
|---|---|---|---|---|---|---|---|
| 1 | W1991698050:F2:D1 | `F[1,2) (q_1 > 0.4)` | `(F[1,2] (q1 > 0.4)) <-> true` | near | - | yes | {"formula": "(F[1,2] (q1 > 0.4)) <-> true"} |
| 1 | W2048178754:F1:D1 | `F[0,1) varphi` | `(F[0,1] varphi)` | near | - | yes | {"formula": "(F[0,1] varphi)"} |
| 1 | W2280377303:F1:D1 | `F[3,4] varphi` | `F[3,4] varphi` | equivalent | equivalent | yes | {"formula": "F[3,4] varphi"} |
| 1 | W2797213222:F2:D1 | `G[2,inf] (x >= 10)` | `G[2,inf] (x > 10)` | near | - | yes | {"formula": "G[2,inf] (x > 10)"} |
| 1 | W2952283602:F1:D1 | `a U[0,2) b` | `F[0,2] (word_has_b && (b_time < 2) && (forall t < b_time (word[t] == 'a')))` | unparseable | - | no | {"formula": "F[0,2] (word_has_b && (b_time < 2) && (forall t < b_time (word[t] == 'a')))"} |
| 1 | W2956034981:F2:D1 | `F[1,2) (x_1 > 0.4)` | `F[1,2] (x1 > 0.4)` | near | - | yes | {"formula": "F[1,2] (x1 > 0.4)"} |
| 1 | W2962741219:P1:D1 | `G[0,tau] (x < pi)` | `G[0,tau] (x < pi)` | equivalent | equivalent | yes | {"formula": "G[0,tau] (x < pi)"} |
| 1 | W2965407852:F2:D1 | `G[2,inf] (y >= 10)` | `G[2,inf] (y > 10)` | near | - | yes | {"formula": "G[2,inf] (y > 10)"} |
| 1 | W3010683210:F1:D1 | `G[0,5] (x > 20)` | `G[0,5] (x > 20)` | equivalent | equivalent | yes | {"formula": "G[0,5] (x > 20)"} |
| 1 | W3010683210:F3:D1 | `(x == 1) U[0,5] (y > 10)` | `(F[0,5] (y > 10)) && (G[0,?t] (x == 1))` | unparseable | - | no | {"formula": "(F[0,5] (y > 10)) && (G[0,?t] (x == 1))"} |
| 1 | W3199845923:F1:D1 | `F[0,5] (r_x >= 3)` | `F[0,5] (r_x >= 3.0)` | equivalent | equivalent | yes | {"formula": "F[0,5] (r_x >= 3.0)"} |
| 1 | W4287819372:F1:D1 | `(sigma_1 > 5) U[0,10] (sigma_2 < 0.2)` | `(F[0,10] (battery_level < 0.2)) -> (G[0,?] velocity > 5)` | unparseable | - | no | {"formula": "(F[0,10] (battery_level < 0.2)) -> (G[0,?] velocity > 5)"}   |
| 1 | W4312994663:F1:D1 | `F[0,5] varphi_B` | `F[0,5] in_B` | renamed | equivalent | yes | {"formula": "F[0,5] in_B"} |
| 1 | W4318812138:F1:D1 | `F[3,4] pi` | `F[3,4] pi` | equivalent | equivalent | yes | {"formula": "F[3,4] pi"} |
| 1 | W4362469730:F3:D1 | `F[0,6] (x_4 <= 10)` | `(F[0,d] (vehicles_at_link_4 > 10)) -> (!G[0,inf] vehicles_at_link_4 > 10))` | unparseable | - | no | {"formula": "(F[0,d] (vehicles_at_link_4 > 10)) -> (!G[0,inf] vehicles_at_link_4 > 10))"} |
| 1 | W4386889431:F26:D1 | `G[0,15] (altitude > 0)` | `G[0,15] (altitude > 0)` | equivalent | equivalent | yes | {"formula": "G[0,15] (altitude > 0)"} |
| 1 | W4386889431:F30:D1 | `F[0,10] (x < 5)` | `F[0,10] (x < 5)` | equivalent | equivalent | yes | {"formula": "F[0,10] (x < 5)"} |
| 1 | W4390396230:F7:D1 | `brake U[0,2] no_obstacle` | `(brake_triggered) R[0,2] (!((distance_to_obstacle > unsafe_distance) \|\| (obstacle_present)))` | different | sat_skipped | no | {"formula": "(brake_triggered) R[0,2] (!((distance_to_obstacle > unsafe_distance) \|\| (obstacle_present)))"} |
| 1 | W4402366853:F7:D1 | `F[0,10] (v < 2)` | `F[0,10] (velocity < 2)` | renamed | equivalent | yes | {"formula": "F[0,10] (velocity < 2)"} |
| 1 | W4411552192:F2:D1 | `F[0,200] (speed > 0.5)` | `!F[0,200] (speed > 0.5)` | different | incomparable | no | {"formula": "!F[0,200] (speed > 0.5)"} |
| 1 | W4414808100:F4:D1 | `G[30,630] (theta <= 14.2)` | `G[30,630] (theta < 14.2)` | near | - | yes | {"formula": "G[30,630] (theta < 14.2)"} |
| 1 | W7123348934:F3:D1 | `G[0,inf] (x_1 < 2)` | `G[0,inf] (x_1 < 2.0)` | equivalent | equivalent | yes | {"formula": "G[0,inf] (x_1 < 2.0)"} |
| 1 | W7140135260:F1:D1 | `G[600,700] (x <= 200)` | `G[0,inf] (F[a,b] (600 <= b - a <= 700) -> (blood_sugar <= 200))` | unparseable | - | no | {"formula": "G[0,inf] (F[a,b] (600 <= b - a <= 700) -> (blood_sugar <= 200))"} |
| 1 | W7167737389:F2:D1 | `F[0,10] (x < 10)` | `(F[0,10] x < 10)` | equivalent | equivalent | yes | {"formula": "(F[0,10] x < 10)"} |
| 1 | arxiv_1606.06355:F1:D3 | `G[0,4) psi` | `G[0,4] (inside_square)` | near | - | yes | {"formula": "G[0,4] (inside_square)"} |
| 1 | arxiv_1606.06355:F3:D1 | `G[0,4) psi` | `G[0,4] (inside_square)` | near | - | yes | {"formula": "G[0,4] (inside_square)"} |
| 1 | arxiv_2411.00117:F3:D1 | `true U[5,5] a` | `(F[0,inf] a) && (G[0,5] !a) && (F[5,inf] a)` | different | incomparable | no | {"formula": "(F[0,inf] a) && (G[0,5] !a) && (F[5,inf] a)"} |
| 1 | arxiv_2512.06973:F10:D1 | `F[2,5] Reg_2` | - | unparseable | - | no | It seems the description is incomplete. Could you provide the full requirement or context for "Reg_2 within [2,5]"? |
| 1 | arxiv_2609.34270:F1:D1 | `F[0,30] p_goal` | `F[0,30] goal_reached` | renamed | equivalent | yes | {"formula": "F[0,30] goal_reached"} |
| 1 | arxiv_cs_0702120:F1:D1 | `F[3,4] varphi` | `F[3,4] varphi` | equivalent | equivalent | yes | {"formula": "F[3,4] varphi"} |
| 2 | W1511164163:F5:D1 | `G[90,200] ((82 < V_R) && (V_R < 88))` | `G[90,200] ((repressor_fraction >= 82) && (repressor_fraction <= 88))` | near | - | yes | {"formula": "G[90,200] ((repressor_fraction >= 82) && (repressor_fraction <= 88))"} |
| 2 | W2221585980:F13:D1 | `F[0,30] G[0,10] (speed > 100)` | `(F[0,30] (speed > 100)) U[0,10] (speed > 100)` | different | incomparable | no | {"formula": "(F[0,30] (speed > 100)) U[0,10] (speed > 100)"} |
| 2 | W2233433391:F2:D1 | `G[0,inf] F[0,10] green` | `G[0,inf] (F[0,10] (green_region) U F[0,10] (!green_region))` | unparseable | - | no | {"formula": "G[0,inf] (F[0,10] (green_region) U F[0,10] (!green_region))"} |
| 2 | W2470448410:F6:D1 | `G[0,inf] (phi -> psi)` | `(battery_state < threshold) -> (F[0,inf] low_altitude))` | unparseable | - | no | {"formula": "(battery_state < threshold) -> (F[0,inf] low_altitude))"} |
| 2 | W2470448410:F6:D2 | `G[0,inf] (phi -> psi)` | `(F[0,inf] (quadrotor_altitude > threshold)) -> battery_reserve_sufficient` | different | sat_skipped | no | {"formula": "(F[0,inf] (quadrotor_altitude > threshold)) -> battery_reserve_sufficient"} |
| 2 | W2531762107:P9:D1 | `G[0,tau_1) F[0,tau_2) phi_t1` | `G[0,inf] (F[0,tau_1] phi_t1 -> F[0,tau_2] phi_t1)` | different | weaker | no | {"formula": "G[0,inf] (F[0,tau_1] phi_t1 -> F[0,tau_2] phi_t1)"} |
| 2 | W2941720440:F3:D1 | `F[0,5] G[0,10] (sigma_1 > 0)` | `(F[0,5] sigma_1 > 0) && G[0,10] (sigma_1 > 0)` | different | stronger | no | {"formula": "(F[0,5] sigma_1 > 0) && G[0,10] (sigma_1 > 0)"} |
| 2 | W2962741219:F4:D1 | `F[0,1] G[0,2] (x > 1)` | `(F[0,1] (exists t_1) (G[t_1,t_1+2] x > 1))` | unparseable | - | no | {"formula": "(F[0,1] (exists t_1) (G[t_1,t_1+2] x > 1))"} |
| 2 | W3008764564:F16:D1 | `G[0,inf] (g_1 U[0,inf] a_1_g)` | `(traffic_light_1_green) R[0,inf] (traffic_light_1_amber)` | different | weaker | no | {"formula": "(traffic_light_1_green) R[0,inf] (traffic_light_1_amber)"} |
| 2 | W3024720992:P1:D1 | `G[0,tau] ((x > c_1) && (y < c_2))` | `G[0,tau] ((x > c_1) && (y < c_2))` | equivalent | equivalent | yes | {"formula": "G[0,tau] ((x > c_1) && (y < c_2))"} |
| 2 | W3181989132:F13:D1 | `F[0,2] G[0,8] (\|x\| < 0.3)` | `(F[0,2] (x_in_region [-0.3,0.3])) U[0,8] G[0,inf] (x_in_region [-0.3,0.3])` | unparseable | - | no | {"formula": "(F[0,2] (x_in_region [-0.3,0.3])) U[0,8] G[0,inf] (x_in_region [-0.3,0.3])"} |
| 2 | W4386889431:F27:D1 | `G[30,35] ((87 <= pressure) && (pressure <= 87.5))` | `G[30,35] ((pressure >= 87.5) && (pressure <= 87))` | different | stronger | no | {"formula": "G[30,35] ((pressure >= 87.5) && (pressure <= 87))"} |
| 2 | W4391020624:F7:D1 | `F[20,42] G[0,3] gamma_C` | `(G[20,45] changer) U[20,45] (F[k,k+3] true))` | unparseable | - | no | {"formula": "(G[20,45] changer) U[20,45] (F[k,k+3] true))"} |
| 2 | W4404278136:F6:D1 | `G[0,20] !b` | `!F[0,0.02] b` | unparseable | - | no | {"formula": "!F[0,0.02] b"} |
| 2 | arxiv_2207.00627:F20:D1 | `F[0,20] (lampOn \|\| fireOn)` | `(F[0,20] lamp_on) \|\| (F[0,20] fire_on)` | renamed | equivalent | yes | {"formula": "(F[0,20] lamp_on) \|\| (F[0,20] fire_on)"} |
| 2 | arxiv_2304.03849:F1:D1 | `!(true U[0,2] (\|s\| > 2))` | `G[t,t+2] (\|s(t')\| <= 2)` | unparseable | - | no | {"formula": "G[t,t+2] (\|s(t')\| <= 2)"} |
| 2 | arxiv_2601.13743:F2:D1 | `G[0,30] ((speed < 90) && (RPM < 4000))` | `G[0,30] ((speed < 90) && (RPM < 4000))` | equivalent | equivalent | yes | {"formula": "G[0,30] ((speed < 90) && (RPM < 4000))"} |
| 2 | arxiv_2603.06947:F1:D1 | `F[0,10] G[0,5] (S >= alpha)` | - | unparseable | - | no | {"formula": "(F[0,10] (E[t \in [0,10]] ((S >= alpha) U[t,t+5] (S >= alpha))))"}   Wait — this is not valid STL syntax. The correct way to express "there exists some time t in [0,10] such that S >= alpha always holds true between [t, t+5]" is:  We are to express: - There exists a time t in [0,10] suc |
| 2 | arxiv_2604.12092:F1:D1 | `F[0,10] G[0,2] (y >= 5)` | `(F[0,11] (y >= 5)) && (G[0,3] (y >= 5))` | different | stronger | no | {"formula": "(F[0,11] (y >= 5)) && (G[0,3] (y >= 5))"} |
| 2 | arxiv_2604.14440:F3:D1 | `F[100,200] G[0,300] (x < 0)` | `(F[100,200] (x < 0)) U[0,inf] (F[0,300] (x < 0))` | different | weaker | no | {"formula": "(F[100,200] (x < 0)) U[0,inf] (F[0,300] (x < 0))"} |
| 2 | arxiv_2607.18731:F1:D1 | `G[55,75] !Danger_Zone` | `varphi_4 U[55,75] !in_danger_zone` | different | sat_skipped | no | {"formula": "varphi_4 U[55,75] !in_danger_zone"} |
| 2 | arxiv_2609.33287:F11:D1 | `G[0,2] (at_zone -> planner_active)` | `G[0,2] ((at_parking_approach_zone && active) -> parking_planner_active)` | different | sat_skipped | no | {"formula": "G[0,2] ((at_parking_approach_zone && active) -> parking_planner_active)"} |
| 2 | arxiv_2609.33287:F12:D1 | `F[0,2] (at_zone -> planner_active)` | `(F[0,2] (active_vehicle_at_parking_approach_zone) -> U[0,2] parking_planner_active))` | unparseable | - | no | {"formula": "(F[0,2] (active_vehicle_at_parking_approach_zone) -> U[0,2] parking_planner_active))"} |
| 2 | arxiv_2609.33287:F7:D1 | `G[0,inf] (service_brake && parking_brake)` | `G[0,inf] ((service_brake_available) && (spring_applied_parking_brake_available))` | renamed | equivalent | yes | {"formula": "G[0,inf] ((service_brake_available) && (spring_applied_parking_brake_available))"} |
| 2 | arxiv_2609.33287:F8:D1 | `G[0,inf] (service_brake && parking_brake)` | `G[0,inf] (service_brake \|\| spring_applied_parking_brake)` | different | weaker | no | {"formula": "G[0,inf] (service_brake \|\| spring_applied_parking_brake)"} |
| 3 | W1511164163:P1:D1 | `F[0,T] G[0,T_1] F[0,T_2] (X_i >= th_high)` | `G[0,T] (E[0,T_1] stabilised) && (F[0,T_2] (X_i >= th_high))` | unparseable | - | no | {"formula": "G[0,T] (E[0,T_1] stabilised) && (F[0,T_2] (X_i >= th_high))"} |
| 3 | W1935692274:F1:D1 | `(G[0,2] mu_1) && (F[0,3] mu_2)` | `(G[0,2] mu_1) && (F[0,3] mu_2)` | equivalent | equivalent | yes | {"formula": "(G[0,2] mu_1) && (F[0,3] mu_2)"} |
| 3 | W2221585980:F17:D1 | `(F[0,40] (speed > 100)) -> (F[0,30] (rpm > 3000))` | `(F[0,40] (speed > 100)) -> (F[0,30] (engine_speed > 3000))` | renamed | equivalent | yes | {"formula": "(F[0,40] (speed > 100)) -> (F[0,30] (engine_speed > 3000))"} |
| 3 | W2221585980:F5:D1 | `G[0,40] ((dist < d) -> (G[0,20] (v < v_max)))` | `((distance_to_target < d) -> (U[0,20] (!speed > v_max)))` | unparseable | - | no | {"formula": "((distance_to_target < d) -> (U[0,20] (!speed > v_max)))"} |
| 3 | W2221585980:F8:D1 | `G[0,5] ((speed > 100) -> (G[0,5] (rpm > 4000)))` | `(F[0,5] ((speed > 100) -> (X[0,5] (rpm > 4000))))` | unparseable | - | no | {"formula": "(F[0,5] ((speed > 100) -> (X[0,5] (rpm > 4000))))"} |
| 3 | W2233433391:F4:D1 | `G[0,inf] F[0,5] (green && red)` | `(F[0,inf] (agent_1_in_green && agent_2_in_red)) && (G[0,inf] (!((F[0,5] (agent_1_in_green && agent_2_in_red)) \|\| (!F[0,5] (agent_1_in_green && agent_2_in_red))))` | unparseable | - | no | {"formula": "(F[0,inf] (agent_1_in_green && agent_2_in_red)) && (G[0,inf] (!((F[0,5] (agent_1_in_green && agent_2_in_red)) \|\| (!F[0,5] (agent_1_in_green && agent_2_in_red))))"}   |
| 3 | W2549790574:F36:D1 | `G[0,30] ((speed > 100) -> (G[0,40] (rpm > 4000)))` | `(F[0,30] ((speed > 100) -> (X[0,40] (rpm > 4000))))` | unparseable | - | no | {"formula": "(F[0,30] ((speed > 100) -> (X[0,40] (rpm > 4000))))"} |
| 3 | W2571592482:F5:D1 | `!F[0,100] G[0,1] (FuelFlowRate == 0)` | `(G[0,100] (! (fuel_flow_rate == 0))) -> (! F[0,1] (fuel_flow_rate == 0)))` | unparseable | - | no | {"formula": "(G[0,100] (! (fuel_flow_rate == 0))) -> (! F[0,1] (fuel_flow_rate == 0)))"} |
| 3 | W2626784874:P4:D1 | `(G[t_1,t_2] varphi_1) && (F[t_2,t_3] varphi_2)` | `(G[t_1,t_2] varphi_1) && (F[t_2,t_3] varphi_2) -> varphi_3` | different | sat_skipped | no | {"formula": "(G[t_1,t_2] varphi_1) && (F[t_2,t_3] varphi_2) -> varphi_3"} |
| 3 | W2724829812:F9:D1 | `F[0,inf] (on && (F(0,5] on))` | `(F[0,inf] on) && (F[0,5] on)` | different | incomparable | no | {"formula": "(F[0,inf] on) && (F[0,5] on)"} |
| 3 | W2965407852:F3:D1 | `G[0,inf] ((y <= -10) -> (F[0,2] (y >= 10)))` | `G[0,inf] ((y < -10) -> (F[0,2] (y > 10)))` | near | - | yes | {"formula": "G[0,inf] ((y < -10) -> (F[0,2] (y > 10)))"} |
| 3 | W2972234768:F2:D1 | `(G[0,30] (RPM <= 4000)) && (G[0,30] (Speed <= 100))` | `G[0,30] ((RPM < 4000) && (Speed < 100))` | near | - | yes | {"formula": "G[0,30] ((RPM < 4000) && (Speed < 100))"} |
| 3 | W3046650501:F12:D1 | `F[0,inf] G[0,1] ((s > 0.4) && (s < 0.6))` | `(phi = F G[0,inf] ((s > 0.4) && (s < 0.6)))` | unparseable | - | no | {"formula": "(phi = F G[0,inf] ((s > 0.4) && (s < 0.6)))"} |
| 3 | W3166517978:F1:D1 | `G[0,inf] (p -> (true U[0,5] q))` | `G[0,inf] ((p) -> (F[0,5] q))` | equivalent | equivalent | yes | {"formula": "G[0,inf] ((p) -> (F[0,5] q))"} |
| 3 | W3206558114:F2:D1 | `G[0,inf] !((d_h < 500) && (d_v < 100))` | `G[0,inf] !((d_h < 500) && (d_v < 100))` | equivalent | equivalent | yes | {"formula": "G[0,inf] !((d_h < 500) && (d_v < 100))"} |
| 3 | W4290087497:F2:D1 | `G[2,4] ((x_0 - x_1 >= 4) -> (F[3,10] (x_0 - x_1 <= -3)))` | `(F[2,4] ((x0 - x1 >= 4) -> F[3,13] (x0 - x1 <= -3)))` | different | weaker | no | {"formula": "(F[2,4] ((x0 - x1 >= 4) -> F[3,13] (x0 - x1 <= -3)))"} |
| 3 | W4293399542:F16:D1 | `F[0,inf] G[0,inf] !b` | `(F[0,inf] b) -> (!F[0,inf] b))` | unparseable | - | no | {"formula": "(F[0,inf] b) -> (!F[0,inf] b))"} |
| 3 | W4311273059:F1:D1 | `(G[0,10] (PACE_COUNT <= 15)) && (F[0,10] (PACE_COUNT >= 8))` | `(G[0,10] (PACE COUNT < 15)) && (F[0,inf] (PACE COUNT > 8))` | unparseable | - | no | {"formula": "(G[0,10] (PACE COUNT < 15)) && (F[0,inf] (PACE COUNT > 8))"} |
| 3 | W4312828861:F1:D1 | `F[10,20] ((G[0,5] (x >= 0)) U[0,inf] (y <= 0))` | `(F[10-20,10-15] x > 0) && (F[10-15,10-15] !y < 0)` | unparseable | - | no | {"formula": "(F[10-20,10-15] x > 0) && (F[10-15,10-15] !y < 0)"}   |
| 3 | W4362469730:F5:D1 | `F[0,6] ((x_3 <= 10) && (x_4 <= 10) && (x_5 <= 10))` | `(F[0,inf] ((count_vehicles_3 < 10) \|\| (count_vehicles_4 < 10) \|\| (count_vehicles_5 < 10))) && (d = 6)` | unparseable | - | no | {"formula": "(F[0,inf] ((count_vehicles_3 < 10) \|\| (count_vehicles_4 < 10) \|\| (count_vehicles_5 < 10))) && (d = 6)"}   |
| 3 | W4403799341:P3:D1 | `G[0,inf] (P -> (G[0,k] Q))` | `(P -> (F[0,k] Q))` | different | weaker | no | {"formula": "(P -> (F[0,k] Q))"} |
| 3 | W4412953666:F16:D1 | `G[0,inf] (ReqNewGear -> (F[150,1205] NewGear))` | `(F[0,150] gear_change_requested) -> (F[0,1205] gear_change)` | different | incomparable | no | {"formula": "(F[0,150] gear_change_requested) -> (F[0,1205] gear_change)"} |
| 3 | arxiv_2305.09116:P5:D1 | `(G[a,b] varphi_1) && (F[b,c] varphi_2)` | `G[a,b] varphi_1 && F[b,c] varphi_2` | equivalent | equivalent | yes | {"formula": "G[a,b] varphi_1 && F[b,c] varphi_2"} |
| 3 | arxiv_2604.24540:F2:D1 | `G[0,inf] (ControlLoopStart -> (F[0,12] ControlLoopFinish))` | `(ControlLoopStart -> F[0,12ms] ControlLoopFinish)` | unparseable | - | no | {"formula": "(ControlLoopStart -> F[0,12ms] ControlLoopFinish)"} |
| 3 | arxiv_2604.24540:F2:D2 | `G[0,inf] (ControlLoopStart -> (F[0,12] ControlLoopFinish))` | `(p -> F[0,12] q))` | unparseable | - | no | {"formula": "(p -> F[0,12] q))"} |
| 4+ | W2531762107:P3:D1 | `(G[0,tau_1) p_region1) && (F[tau_2,tau_3) (p_region2 && (F[tau_4,tau_5) p_region1)))` | `(G[0,tau_1] in_region_1) && (F[tau_2,tau_3] in_region_2) && (F[tau_4,tau_5] in_region_1) && (tau_4 > tau_3))` | unparseable | - | no | {"formula": "(G[0,tau_1] in_region_1) && (F[tau_2,tau_3] in_region_2) && (F[tau_4,tau_5] in_region_1) && (tau_4 > tau_3))"} |
| 4+ | W2965407852:P4:D1 | `G[0,inf] ((W_i_s && !D_i_s) -> (F[0,t_1] (D_i_s \|\| !W_i_s)))` | `G[0,inf] ((visible_i && !detected_by_s_i) -> (F[0,t_1] (detected_by_s_i \|\| !visible_i)))` | renamed | equivalent | yes | {"formula": "G[0,inf] ((visible_i && !detected_by_s_i) -> (F[0,t_1] (detected_by_s_i \|\| !visible_i)))"} |
| 4+ | W3007704824:F1:D1 | `G[0,inf] (alarm -> ((F[0,10] allclear) \|\| (F[10,10] shutdown)))` | `(alarm -> (F[0,10] shutdown) \|\| (F[0,?] all_clear -> !shutdown))` | unparseable | - | no | {"formula": "(alarm -> (F[0,10] shutdown) \|\| (F[0,?] all_clear -> !shutdown))"}   |
| 4+ | W3008764564:F22:D1 | `G[0,inf] ((detect && !g_1) -> (F[0,3] g_1))` | `(car_detected_R1 && !light_green) -> F[0,3] light_green)` | unparseable | - | no | {"formula": "(car_detected_R1 && !light_green) -> F[0,3] light_green)"} |
| 4+ | W3008764564:P1:D1 | `G[0,inf] (searching -> (F[1,T_s] !searching))` | `(searching -> (F[0,inf] (time_limited_searching)))` | different | sat_skipped | no | {"formula": "(searching -> (F[0,inf] (time_limited_searching)))"} |
| 4+ | W3046650501:F8:D1 | `(F[0,inf] G[0,5] inside_B1) && (G[0,inf] !inside_B3) && (G[0,inf] !inside_C)` | `(F[0,inf] in_B1_5) && (G[0,inf] !in_B3) && (G[0,inf] !in_C))` | unparseable | - | no | {"formula": "(F[0,inf] in_B1_5) && (G[0,inf] !in_B3) && (G[0,inf] !in_C))"} |
| 4+ | W4312994663:F4:D1 | `(F[0,inf] varphi_L_1) && (G[12,17] !varphi_L_2) && (F[0,inf] varphi_L_3) && (F[8,12] varphi_L_4)` | `(F[0,inf] ((in_L_1 \|\| in_L_3)) && (G[12,17] !in_L_2) && F[8,12] in_L_4)` | different | weaker | no | {"formula": "(F[0,inf] ((in_L_1 \|\| in_L_3)) && (G[12,17] !in_L_2) && F[8,12] in_L_4)"} |
| 4+ | W4388964848:P8:D1 | `!mu_st -> (F[0,tau_tr] G[0,tau_st] mu_st)` | `(! (mu_st)) U[0,tau_tr] (F[0,tau_st] mu_st))` | unparseable | - | no | {"formula": "(! (mu_st)) U[0,tau_tr] (F[0,tau_st] mu_st))"} |
| 4+ | W4389115883:F3:D1 | `(F[0,5] p) -> (G[6,15] !p)` | `(F[0,5] bad_event) -> (G[6,15] !bad_event)` | renamed | equivalent | yes | {"formula": "(F[0,5] bad_event) -> (G[6,15] !bad_event)"} |
| 4+ | W4391021338:F7:D1 | `(F[0,6] A_1) && (G[14,15] A_2) && (F[22,25] A_3)` | `(F[0,6] in_A_1) && (G[14,15] in_A_2) && (F[22,25] in_A_3)` | renamed | equivalent | yes | {"formula": "(F[0,6] in_A_1) && (G[14,15] in_A_2) && (F[22,25] in_A_3)"}   |
| 4+ | W4404706362:F2:D1 | `(G[0,1] !b) && (G[0,inf] (a -> (G[0,10] !b)))` | `(!b_0) && (!((a && b) U[0,10]))` | unparseable | - | no | {"formula": "(!b_0) && (!((a && b) U[0,10]))"} |
| 4+ | W4406233973:F1:D1 | `(F[0,5] G[58,66] (x >= 0.05)) && (G[14,31] (x < 0.3)) && (G[45,52] (x < 0.04))` | `(F[0,5] G[5,inf] (signal >= 0.05)) && (G[0,inf] ((F[58,66] signal >= 0.05) -> (signal < 0.3))) && (G[14,31] (signal < 0.3)) && (G[45,52] (signal < 0.04))` | different | stronger | no | {"formula": "(F[0,5] G[5,inf] (signal >= 0.05)) && (G[0,inf] ((F[58,66] signal >= 0.05) -> (signal < 0.3))) && (G[14,31] (signal < 0.3)) && (G[45,52] (signal < 0.04))"}   |
| 4+ | W4413521524:F14:D1 | `(G[4,6] (x_1 >= 9)) && (F[10,12] (x_1 <= -10)) && (G[16,18] (x_1 <= -12)) && (F[22,24] (x_1 >= 13)) && (G[28,30] (x_1 <= -15))` | `(G[4,6] (\|x1 - 9\| > \|x1 - x1_9\|)) && (F[10,12] x1 <= -10) && (R[16,18] (x1 <= -12)) && (F[22,24] (\|x1 - 13\| > 0)) && (G[14,16] (x1 <= -15))` | unparseable | - | no | {"formula": "(G[4,6] (\|x1 - 9\| > \|x1 - x1_9\|)) && (F[10,12] x1 <= -10) && (R[16,18] (x1 <= -12)) && (F[22,24] (\|x1 - 13\| > 0)) && (G[14,16] (x1 <= -15))"}   |
| 4+ | arxiv_1606.06355:F6:D1 | `G[0,inf] ((F[0,40) psi_A) && (F[0,40) psi_B) && (F[0,40) psi_C))` | `(F[0,40] in_A) && (F[0,40] in_B) && (F[0,40] in_C) && (F[40,80] in_A) && (F[40,80] in_B) && (F[40,80] in_C) && ...` | unparseable | - | no | {"formula": "(F[0,40] in_A) && (F[0,40] in_B) && (F[0,40] in_C) && (F[40,80] in_A) && (F[40,80] in_B) && (F[40,80] in_C) && ..."}   |
| 4+ | arxiv_2304.14886:F4:D1 | `(G[0,100] !((x - p_x < 1) && (x - p_x > -1) && (y - p_y < 1) && (y - p_y > -1))) && (F[90,100] ((x - 0 < 0.1) && (x - 0 > -0.1) && (y - 0 < 0.1) && (y - 0 > -0.1)))` | `G[0,100] !( (dist_h < 1) U (dist_v < 1) ) && F[90,100] (dist_h <= 0.1 && dist_v <= 0.1 && (x == 0 && y == 0))` | unparseable | - | no | {"formula": "G[0,100] !( (dist_h < 1) U (dist_v < 1) ) && F[90,100] (dist_h <= 0.1 && dist_v <= 0.1 && (x == 0 && y == 0))"} |
