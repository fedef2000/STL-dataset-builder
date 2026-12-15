# Luciole-8B-Instruct-1.1 on the test set

Each description of the test set (step 10) given to the model with the round trip's prompt; the answer compared with the dataset's formula by the comparator, then stlsat (`src/evaluation/evaluate.py`). Correct: equivalent, renamed or near, or the same meaning for stlsat. Mean over complexities: the plain mean of the four accuracies, each counting the same. Strict format: the answer is the JSON alone (generation stops when the JSON is closed, so only text before it counts against).

Generation: backend transformers, dtype bfloat16, decoding greedy, max_new_tokens 256, model_code transformers.

## Test

| Complexity | Correct | Answer in strict format | No formula found | Formula stlgen can't read |
|---|---|---|---|---|
| 1 | 3/30 (10%) | 25/30 (83%) | 4 | 13 |
| 2 | 2/25 (8%) | 22/25 (88%) | 2 | 11 |
| 3 | 2/25 (8%) | 19/25 (76%) | 5 | 10 |
| 4+ | 0/15 (0%) | 13/15 (87%) | 2 | 10 |
| all | 7/95 (7%) | 79/95 (83%) | 13 | 44 |

Mean over complexities: **6.5%**.

| Complexity | equivalent | renamed | near | different | unparseable | of the different, same meaning for stlsat |
|---|---|---|---|---|---|---|
| 1 | 0 | 2 | 1 | 10 | 17 | 0 |
| 2 | 1 | 1 | 0 | 10 | 13 | 0 |
| 3 | 2 | 0 | 0 | 8 | 15 | 0 |
| 4+ | 0 | 0 | 0 | 3 | 12 | 0 |

Generic domain: 4/43 (9%); specific: 3/52 (6%).

## Paraphrases

**Partial:** 496 of 544 descriptions answered so far.

| Complexity | Correct | Answer in strict format | No formula found | Formula stlgen can't read |
|---|---|---|---|---|
| 1 | 18/164 (11%) | 132/164 (80%) | 30 | 81 |
| 2 | 8/110 (7%) | 102/110 (93%) | 6 | 74 |
| 3 | 10/134 (7%) | 109/134 (81%) | 21 | 85 |
| 4+ | 0/88 (0%) | 72/88 (82%) | 13 | 58 |
| all | 36/496 (7%) | 415/496 (84%) | 70 | 298 |

Mean over complexities: **6.4%**.

| Complexity | equivalent | renamed | near | different | unparseable | of the different, same meaning for stlsat |
|---|---|---|---|---|---|---|
| 1 | 8 | 4 | 6 | 35 | 111 | 0 |
| 2 | 5 | 1 | 1 | 23 | 80 | 0 |
| 3 | 5 | 0 | 5 | 18 | 106 | 0 |
| 4+ | 0 | 0 | 0 | 17 | 71 | 0 |

Generic domain: 20/238 (8%); specific: 16/258 (6%).

Per original description (87): every paraphrase correct 0, none 67, some 20.

## The answers (test)

| Complexity | id | dataset's formula | model's formula | level | stlsat | correct | answer as written |
|---|---|---|---|---|---|---|---|
| 1 | W1991698050:F2:D1 | `F[1,2) (q_1 > 0.4)` | `◇∃[1,2] (q1(t) > 0.4)` | unparseable | - | no | {"formula": "◇∃[1,2] (q1(t) > 0.4)"} |
| 1 | W2048178754:F1:D1 | `F[0,1) varphi` | `F[0,1] varphi` | near | - | yes | {"formula": "F[0,1] varphi"} |
| 1 | W2280377303:F1:D1 | `F[3,4] varphi` | `G[0,3] varphi && G[1,inf] (!varphi)` | different | stronger | no | {"formula": "G[0,3] varphi && G[1,inf] (!varphi)"} |
| 1 | W2797213222:F2:D1 | `G[2,inf] (x >= 10)` | `G[2,inf] (x > 10)}` | unparseable | - | no | {"formula": "G[2,inf] (x > 10)}"} |
| 1 | W2952283602:F1:D1 | `a U[0,2) b` | - | unparseable | - | no | To translate the description into Signal Temporal Logic (STL), we interpret the requirement as follows:  - **"words that have a letter b"** → we need to refer to a signal `b` that appears in some word. - **"with time stamp < 2"** → the time index (or occurrence time) of the letter `b` must be less t |
| 1 | W2956034981:F2:D1 | `F[1,2) (x_1 > 0.4)` | `E[1,2) (x1(t) > 0.4)}` | unparseable | - | no | {"formula": "E[1,2) (x1(t) > 0.4)}"} |
| 1 | W2962741219:P1:D1 | `G[0,tau] (x < pi)` | `G[0,inf] ((0 <= x) && (x < pi))` | different | sat_skipped | no | {"formula": "G[0,inf] ((0 <= x) && (x < pi))"} |
| 1 | W2965407852:F2:D1 | `G[2,inf] (y >= 10)` | - | unparseable | - | no | {"formula": "G[2,inf] (y > 10)}" |
| 1 | W3010683210:F1:D1 | `G[0,5] (x > 20)` | `A[0,5] (x > 20)` | unparseable | - | no | {"formula": "A[0,5] (x > 20)"} |
| 1 | W3010683210:F3:D1 | `(x == 1) U[0,5] (y > 10)` | `∃[0,t̄] (y > 10) ∧ G[0,_ ̄t] (x == 1)}` | unparseable | - | no | {"formula": "∃[0,t̄] (y > 10) ∧ G[0,_ ̄t] (x == 1)}"}   |
| 1 | W3199845923:F1:D1 | `F[0,5] (r_x >= 3)` | `G[0,5] ((r_x < 3.0) -> false) -> G[0,inf] (r_x >= 3.0)` | different | incomparable | no | {"formula": "G[0,5] ((r_x < 3.0) -> false) -> G[0,inf] (r_x >= 3.0)"} |
| 1 | W4287819372:F1:D1 | `(sigma_1 > 5) U[0,10] (sigma_2 < 0.2)` | `(velocity > 5) && G[0,10] ((battery_level < 0.2) -> (! (velocity > 5)))` | different | incomparable | no | {"formula": "(velocity > 5) && G[0,10] ((battery_level < 0.2) -> (! (velocity > 5)))"} |
| 1 | W4312994663:F1:D1 | `F[0,5] varphi_B` | `F[0,5] visit_B` | renamed | equivalent | yes | {"formula": "F[0,5] visit_B"} |
| 1 | W4318812138:F1:D1 | `F[3,4] pi` | `∃[3,4] pi` | unparseable | - | no | {"formula": "∃[3,4] pi"} |
| 1 | W4362469730:F3:D1 | `F[0,6] (x_4 <= 10)` | `( G[0,d] ( count_vehicles(link_4) < 10 ) )` | unparseable | - | no | {"formula": "( G[0,d] ( count_vehicles(link_4) < 10 ) )"} |
| 1 | W4386889431:F26:D1 | `G[0,15] (altitude > 0)` | - | unparseable | - | no | {"formula": "G[0,15] (altitude > 0)}" |
| 1 | W4386889431:F30:D1 | `F[0,10] (x < 5)` | `F[0,10] ((x < 5) U[0,10] x)` | different | sat_skipped | no | {"formula": "F[0,10] ((x < 5) U[0,10] x)"} |
| 1 | W4390396230:F7:D1 | `brake U[0,2] no_obstacle` | `G[0,2] ((brake_triggered) <-> (obstacle_unsafe_dist != no)) && G[2,inf] ((obstacle_unsafe_dist == no) -> (!brake_triggered))` | different | sat_skipped | no | {"formula": "G[0,2] ((brake_triggered) <-> (obstacle_unsafe_dist != no)) && G[2,inf] ((obstacle_unsafe_dist == no) -> (!brake_triggered))"} |
| 1 | W4402366853:F7:D1 | `F[0,10] (v < 2)` | `Exists time X in [0,10] ((velocity(X) < 2))` | unparseable | - | no | {"formula": "Exists time X in [0,10] such that (velocity(X) < 2)}"   Wait — but the description says "a time point", not necessarily at a specific bound like [0,10]. The description doesn't say it must be within [0,10], just "in the next 10 time units", which is [0,10]. But the syntax requires the i |
| 1 | W4411552192:F2:D1 | `F[0,200] (speed > 0.5)` | `G[0,inf] !F[0,200] (speed <= 0.5)` | different | stronger | no | {"formula": "G[0,inf] !F[0,200] (speed <= 0.5)"} |
| 1 | W4414808100:F4:D1 | `G[30,630] (theta <= 14.2)` | - | unparseable | - | no | {"formula": "G[30,630] (theta < 14.2)}" |
| 1 | W7123348934:F3:D1 | `G[0,inf] (x_1 < 2)` | `G[0,inf] ((x_1 < 2.0) -> true)` | different | weaker | no | {"formula": "G[0,inf] ((x_1 < 2.0) -> true)"} |
| 1 | W7140135260:F1:D1 | `G[600,700] (x <= 200)` | `∀t ∀Δ((600 ≤ Δ ≤ 700 ∧ (blood_sugar(t + Δ) > 200)) → ¬blood_sugar(t))` | unparseable | - | no | {"formula": "∀t ∀Δ((600 ≤ Δ ≤ 700 ∧ (blood_sugar(t + Δ) > 200)) → ¬blood_sugar(t))"} |
| 1 | W7167737389:F2:D1 | `F[0,10] (x < 10)` | `G[0,10] ( X[10,inf] (x < 10) )` | unparseable | - | no | {"formula": "G[0,10] ( X[10,inf] (x < 10) )"} |
| 1 | arxiv_1606.06355:F1:D3 | `G[0,4) psi` | `(X p) -> (G[0,4] in_square(p))` | unparseable | - | no | {"formula": "(X p) -> (G[0,4] in_square(p))"} |
| 1 | arxiv_1606.06355:F3:D1 | `G[0,4) psi` | `(X p) -> (G[0,4] in_square(p))` | unparseable | - | no | {"formula": "(X p) -> (G[0,4] in_square(p))"} |
| 1 | arxiv_2411.00117:F3:D1 | `true U[5,5] a` | `a[5]` | unparseable | - | no | {"formula": "a[5]"} |
| 1 | arxiv_2512.06973:F10:D1 | `F[2,5] Reg_2` | `in_Reg_2 U[2,5] (true)` | different | stronger | no | {"formula": "in_Reg_2 U[2,5] (true)"} |
| 1 | arxiv_2609.34270:F1:D1 | `F[0,30] p_goal` | `F[0,30] reach_goal` | renamed | equivalent | yes | {"formula": "F[0,30] reach_goal"} |
| 1 | arxiv_cs_0702120:F1:D1 | `F[3,4] varphi` | `G[0,3] varphi && G[1,inf] (!varphi)` | different | stronger | no | {"formula": "G[0,3] varphi && G[1,inf] (!varphi)"} |
| 2 | W1511164163:F5:D1 | `G[90,200] ((82 < V_R) && (V_R < 88))` | - | unparseable | - | no | To translate this into Signal Temporal Logic (STL), we need to express the **fraction of repressors** as a **signal** (let's call it `fraction_r`), and then describe how it **stabilises** (i.e., becomes constant) over the interval [90, 200] and within the range [82%, 88%].  We'll use: - `F[90,200] ( |
| 2 | W2221585980:F13:D1 | `F[0,30] G[0,10] (speed > 100)` | `?(0,30) ((speed > 100) && (G[0,10] (speed > 100)))` | unparseable | - | no | {"formula": "?(0,30) ((speed > 100) && (G[0,10] (speed > 100)))"} |
| 2 | W2233433391:F2:D1 | `G[0,inf] F[0,10] green` | `(G[0,inf] in_green) U[10,inf] (!in_green)` | different | stronger | no | {"formula": "(G[0,inf] in_green) U[10,inf] (!in_green)"} |
| 2 | W2470448410:F6:D1 | `G[0,inf] (phi -> psi)` | `(battery_state < threshold) -> (altitude <= 10)` | different | sat_skipped | no | {"formula": "(battery_state < threshold) -> (altitude <= 10)"} |
| 2 | W2470448410:F6:D2 | `G[0,inf] (phi -> psi)` | `G[threshold,inf] sufficient_battery` | different | sat_skipped | no | {"formula": "G[threshold,inf] sufficient_battery"} |
| 2 | W2531762107:P9:D1 | `G[0,tau_1) F[0,tau_2) phi_t1` | `G[0,tau_1] ((exists t : t in [0,tau_1]) && ((phi_t1(t) \|\| exists s : s in [0,tau_2 - (t mod tau_2)) && phi_t1(t + s)]))` | unparseable | - | no | {"formula": "G[0,tau_1] ((exists t : t in [0,tau_1]) && ((phi_t1(t) \|\| exists s : s in [0,tau_2 - (t mod tau_2)) && phi_t1(t + s)]))"} |
| 2 | W2941720440:F3:D1 | `F[0,5] G[0,10] (sigma_1 > 0)` | `G[0,5] ((!sigma_1) U[0,5] sigma_1 > 0) && G[5,inf) sigma_1 > 0` | different | sat_skipped | no | {"formula": "G[0,5] ((!sigma_1) U[0,5] sigma_1 > 0) && G[5,inf) sigma_1 > 0"} |
| 2 | W2962741219:F4:D1 | `F[0,1] G[0,2] (x > 1)` | `Exists t_1 ((0 <= t_1 && t_1 <= 1) -> Exists t ((t1 <= t && t <= t1 + 2) && (x > 1)))` | unparseable | - | no | {"formula": "Exists t_1 ((0 <= t_1 && t_1 <= 1) -> Exists t ((t1 <= t && t <= t1 + 2) && (x > 1)))"} |
| 2 | W3008764564:F16:D1 | `G[0,inf] (g_1 U[0,inf] a_1_g)` | `(G[0,inf] green1) -> (G[0,inf] (!amber1 \|\| F[0,inf] (!green1)))` | different | incomparable | no | {"formula": "(G[0,inf] green1) -> (G[0,inf] (!amber1 \|\| F[0,inf] (!green1)))"} |
| 2 | W3024720992:P1:D1 | `G[0,tau] ((x > c_1) && (y < c_2))` | `G[0,	au] ((x > c_1) && (y < c_2))` | renamed | equivalent | yes | {"formula": "G[0,\tau] ((x > c_1) && (y < c_2))"} |
| 2 | W3181989132:F13:D1 | `F[0,2] G[0,8] (\|x\| < 0.3)` | `(exists t_1 in [0,2) ((x(t_1) in [-0.3,0.3]) && (forall t in [t_1, t_1+8) (x(t) in [-0.3,0.3]) ))}` | unparseable | - | no | {"formula": "(exists t_1 in [0,2) ((x(t_1) in [-0.3,0.3]) && (forall t in [t_1, t_1+8) (x(t) in [-0.3,0.3]) ))}"} |
| 2 | W4386889431:F27:D1 | `G[30,35] ((87 <= pressure) && (pressure <= 87.5))` | `(87.5 <= pressure <= 87) U[30,35] always` | unparseable | - | no | {"formula": "(87.5 <= pressure <= 87) U[30,35] always"} |
| 2 | W4391020624:F7:D1 | `F[20,42] G[0,3] gamma_C` | `(G[k,20] CHANGER && G[20,inf] CHANGER) U[k,45] (!CHANGER -> F[0,3] CHANGER)` | different | sat_skipped | no | {"formula": "(G[k,20] CHANGER && G[20,inf] CHANGER) U[k,45] (!CHANGER -> F[0,3] CHANGER)"} |
| 2 | W4404278136:F6:D1 | `G[0,20] !b` | `G[0,20] !b` | equivalent | equivalent | yes | {"formula": "G[0,20] !b"} |
| 2 | arxiv_2207.00627:F20:D1 | `F[0,20] (lampOn \|\| fireOn)` | - | unparseable | - | no | {"formula": "F[0,20] (lamp_on \|\| fire_on)}" |
| 2 | arxiv_2304.03849:F1:D1 | `!(true U[0,2] (\|s\| > 2))` | `forall t_prime in [t, t + 2]: abs(s(t_prime)) <= 2` | unparseable | - | no | {"formula": "forall t_prime in [t, t + 2]: abs(s(t_prime)) <= 2"} |
| 2 | arxiv_2601.13743:F2:D1 | `G[0,30] ((speed < 90) && (RPM < 4000))` | `(G[0,30] (speed < 90)) && (G[0,30] (\|RPM\| < 4000))` | different | stronger | no | {"formula": "(G[0,30] (speed < 90)) && (G[0,30] (RPM < 4000))")}   Wait — correction based on your syntax: RPM is likely a signal, not a name. Since it's not given a name, and the description says "RPM should be always less than 4000", we treat it as a signal expression. So the correct formula is:   |
| 2 | arxiv_2603.06947:F1:D1 | `F[0,10] G[0,5] (S >= alpha)` | `E[0,10] (∃t ∈ [0,10] ((S >= alpha) U[t, t+5] always)))` | unparseable | - | no | {"formula": "E[0,10] (∃t ∈ [0,10] ((S >= alpha) U[t, t+5] always)))"} |
| 2 | arxiv_2604.12092:F1:D1 | `F[0,10] G[0,2] (y >= 5)` | `(G[0,11] (y < 5)) -> (G[11,inf] (y >= 5))` | different | weaker | no | {"formula": "(G[0,11] (y < 5)) -> (G[11,inf] (y >= 5))"} |
| 2 | arxiv_2604.14440:F3:D1 | `F[100,200] G[0,300] (x < 0)` | `(exists t : 100 <= t < 200 && G[t,t+299] (x < 0))` | unparseable | - | no | {"formula": "(exists t : 100 <= t < 200 && G[t,t+299] (x < 0))"} |
| 2 | arxiv_2607.18731:F1:D1 | `G[55,75] !Danger_Zone` | `( ! (in_Danger [55,75]) ) G[0,inf]` | unparseable | - | no | {"formula": "( ! (in_Danger [55,75]) ) G[0,inf]"}   |
| 2 | arxiv_2609.33287:F11:D1 | `G[0,2] (at_zone -> planner_active)` | `G[0,2] ((vehicle_at_parking_zone && active_parking_approach) -> active_parking_planner)` | different | sat_skipped | no | {"formula": "G[0,2] ((vehicle_at_parking_zone && active_parking_approach) -> active_parking_planner)"} |
| 2 | arxiv_2609.33287:F12:D1 | `F[0,2] (at_zone -> planner_active)` | `F[0,2] ( (!event_triggered) && ((vehicle_at_parking_zone) -> (parking_planner_active)))` | different | sat_skipped | no | {"formula": "F[0,2] ( (!event_triggered) && ((vehicle_at_parking_zone) -> (parking_planner_active)))"} |
| 2 | arxiv_2609.33287:F7:D1 | `G[0,inf] (service_brake && parking_brake)` | `(always (service_brake)) && (always (parking_brake_spring_applied))` | unparseable | - | no | {"formula": "(always (service_brake)) && (always (parking_brake_spring_applied))"} |
| 2 | arxiv_2609.33287:F8:D1 | `G[0,inf] (service_brake && parking_brake)` | `(always (service_brake_available) && (always (parking_brake_available)))` | unparseable | - | no | {"formula": "(always (service_brake_available) && (always (parking_brake_available)))"} |
| 3 | W1511164163:P1:D1 | `F[0,T] G[0,T_1] F[0,T_2] (X_i >= th_high)` | `(F[0,T] (X_i >= th_high)) U[0,T] (G[0,T_1] (!((X_i < th_high) U[0,X_i] (X_i < th_high)))))` | unparseable | - | no | {"formula": "(F[0,T] (X_i >= th_high)) U[0,T] (G[0,T_1] (!((X_i < th_high) U[0,X_i] (X_i < th_high)))))"} |
| 3 | W1935692274:F1:D1 | `(G[0,2] mu_1) && (F[0,3] mu_2)` | `(G[0,2] mu_1) U[0,3] (F[0,inf] mu_2)` | different | weaker | no | {"formula": "(G[0,2] mu_1) U[0,3] (F[0,inf] mu_2)"} |
| 3 | W2221585980:F17:D1 | `(F[0,40] (speed > 100)) -> (F[0,30] (rpm > 3000))` | - | unparseable | - | no | {"formula": "G[0,40] (speed > 100) -> G[0,30] (G[0,?](engine_speed > 3000 && (t - t0 < 30)) )} — Wait, no t0. Let's use the signal time directly.  Better version:  {"formula": "G[0,40] (speed > 100) -> (exists t in [0,30) such that (engine_speed > 3000) && (t < t_now))")}  But Signal Temporal Logic  |
| 3 | W2221585980:F5:D1 | `G[0,40] ((dist < d) -> (G[0,20] (v < v_max)))` | `(distance_to_target < d) -> (G[0,20] (!(speed > v_max)))` | different | weaker | no | {"formula": "(distance_to_target < d) -> (G[0,20] (!(speed > v_max)))"} |
| 3 | W2221585980:F8:D1 | `G[0,5] ((speed > 100) -> (G[0,5] (rpm > 4000)))` | - | unparseable | - | no | {"formula": "G[0,5] ((speed > 100) -> (G[0,5] (rpm >= 4000 -> true)) && F[5,inf] (speed < 100 -> false))")}Wait — this is not correct as written. Let me fix it to match the description exactly.  The description says: - Whenever within the first 5 seconds, the vehicle speed goes over 100 → that is, i |
| 3 | W2233433391:F4:D1 | `G[0,inf] F[0,5] (green && red)` | `(G[0,inf] ((agent1_visit G[t,t] green_region) && (agent2_visit G[t,t] red_region))) \|\| (G[0,inf] (agent1_visit O[t,t] green_region) && G[0,inf] (agent2_visit O[t,t] red_region)))` | unparseable | - | no | {"formula": "(G[0,inf] ((agent1_visit R[t,t+5] green_region)) && (G[0,inf] ((agent2_visit L[t,t+5] red_region))))")}   Wait — correction based on the requirement:   "agents 1 and 2 will periodically simultaneously visit the green and the red region, respectively"   → agent1 visits green, agent2 visi |
| 3 | W2549790574:F36:D1 | `G[0,30] ((speed > 100) -> (G[0,40] (rpm > 4000)))` | `G[0,30] ((speed > 100) -> (G[30,70] (rpm >= 4000)))` | different | incomparable | no | {"formula": "G[0,30] ((speed > 100) -> (G[30,70] (rpm >= 4000)))"} |
| 3 | W2571592482:F5:D1 | `!F[0,100] G[0,1] (FuelFlowRate == 0)` | `G[0,100] !((F[0,t] fuel_flow_rate == 0) && (t - start_of_interval > 1))` | unparseable | - | no | {"formula": "G[0,100] !((F[0,t] fuel_flow_rate == 0) && (t - start_of_interval > 1))"} |
| 3 | W2626784874:P4:D1 | `(G[t_1,t_2] varphi_1) && (F[t_2,t_3] varphi_2)` | - | unparseable | - | no | {"formula": "(G[t_1,t_2] varphi_1) && (F[t_2,t_3] varphi_2) -> varphi_3")} |
| 3 | W2724829812:F9:D1 | `F[0,inf] (on && (F(0,5] on))` | - | unparseable | - | no | {"formula": "(E[0,inf] on_pressed) && (E[0,5] (on_pressed -> !on_pressed))")}  Wait — that's not correct. The description says: "then there is an instant when 'on' is pressed, and then it is pressed again before 5 time units" — meaning:  1. There exists some time ≥ 0 when 'on' is pressed (E[0,inf] o |
| 3 | W2965407852:F3:D1 | `G[0,inf] ((y <= -10) -> (F[0,2] (y >= 10)))` | `G[0,2] (((y < -10) -> (U[0,2] (y > 10))))` | unparseable | - | no | {"formula": "G[0,2] (((y < -10) -> (U[0,2] (y > 10))))"} |
| 3 | W2972234768:F2:D1 | `(G[0,30] (RPM <= 4000)) && (G[0,30] (Speed <= 100))` | - | unparseable | - | no | {"formula": "(G[0,30] (RPM < 4000)) && (G[0,30] (Speed < 100)) -> (forall t in [0,30] (RPM[t] < 4000 && Speed[t] < 100))")}  Wait — no. That's not correct. The description says **between time 0 and 30 seconds**, meaning the condition must hold for **all** times in that interval. But the formula abov |
| 3 | W3046650501:F12:D1 | `F[0,inf] G[0,1] ((s > 0.4) && (s < 0.6))` | `G[0,inf] phi && G[0,1] ((s > 0.4 && s < 0.6) -> F[0,epsilon](desired_achieved_in_short_term)))` | unparseable | - | no | {"formula": "G[0,inf] phi && G[0,1] ((s > 0.4 && s < 0.6) -> F[0,epsilon](desired_achieved_in_short_term)))"} |
| 3 | W3166517978:F1:D1 | `G[0,inf] (p -> (true U[0,5] q))` | `G true ((p) -> (exists t (p U[0,5] q)))}` | unparseable | - | no | {"formula": "G true ((p) -> (exists t (p U[0,5] q)))}"} |
| 3 | W3206558114:F2:D1 | `G[0,inf] !((d_h < 500) && (d_v < 100))` | `G[0,inf] (!((d_h < 500) && (d_v < 100)))` | equivalent | equivalent | yes | {"formula": "G[0,inf] (!((d_h < 500) && (d_v < 100)))"} |
| 3 | W4290087497:F2:D1 | `G[2,4] ((x_0 - x_1 >= 4) -> (F[3,10] (x_0 - x_1 <= -3)))` | `(F[2,4] ((x0 - x1 >= 4) -> ((x0 - x1 <= -3) && (X < = [3,13] (3 + X))))))` | unparseable | - | no | {"formula": "(F[2,4] ((x0 - x1 >= 4) -> ((x0 - x1 <= -3) && (X < = [3,13] (3 + X))))))"} |
| 3 | W4293399542:F16:D1 | `F[0,inf] G[0,inf] !b` | `G[x_b,inf) !see_b` | different | sat_skipped | no | {"formula": "G[x_b,inf) !see_b"} |
| 3 | W4311273059:F1:D1 | `(G[0,10] (PACE_COUNT <= 15)) && (F[0,10] (PACE_COUNT >= 8))` | `(G[0,10] (pace_count < 15)) && (G[0,inf] ((pace_count -> (pace_count > 8))))` | different | sat_skipped | no | {"formula": "(G[0,10] (pace_count < 15)) && (G[0,inf] ((pace_count -> (pace_count > 8))))"} |
| 3 | W4312828861:F1:D1 | `F[10,20] ((G[0,5] (x >= 0)) U[0,inf] (y <= 0))` | `G[10,inf) ((x >= 0) && (x - now >= 5 && x - now < inf)) && G[0,10] (! (y < 0)) && (now >= -20 && now < 0)` | different | sat_skipped | no | {"formula": "G[10,inf) ((x >= 0) && (x - now >= 5 && x - now < inf)) && G[0,10] (! (y < 0)) && (now >= -20 && now < 0)"} |
| 3 | W4362469730:F5:D1 | `F[0,6] ((x_3 <= 10) && (x_4 <= 10) && (x_5 <= 10))` | `( (F[3,inf] (vehicles_at_link_3 < 10)) && (F[4,inf] (vehicles_at_link_4 < 10)) && (F[5,inf] (vehicles_at_link_5 < 10)) ) && ( G[0,6] ( (vehicles_at_link_3 + vehicles_at_link_4 + vehicles_at_link_5) < 30 ) ) }` | unparseable | - | no | {"formula": "( (F[3,inf] (vehicles_at_link_3 < 10)) && (F[4,inf] (vehicles_at_link_4 < 10)) && (F[5,inf] (vehicles_at_link_5 < 10)) ) && ( G[0,6] ( (vehicles_at_link_3 + vehicles_at_link_4 + vehicles_at_link_5) < 30 ) ) }"}   |
| 3 | W4403799341:P3:D1 | `G[0,inf] (P -> (G[0,k] Q))` | `G[0,k] ((P -> G[0,k] Q))` | different | weaker | no | {"formula": "G[0,k] ((P -> G[0,k] Q))"} |
| 3 | W4412953666:F16:D1 | `G[0,inf] (ReqNewGear -> (F[150,1205] NewGear))` | `G[0,150] ((shift_request) -> (exists t_1 ((150 <= t_1) && (t_1 <= 1205)) && (gear_change(t_1))))` | unparseable | - | no | {"formula": "G[0,150] ((shift_request) -> (exists t_1 ((150 <= t_1) && (t_1 <= 1205)) && (gear_change(t_1))))"} |
| 3 | arxiv_2305.09116:P5:D1 | `(G[a,b] varphi_1) && (F[b,c] varphi_2)` | `(G[a,b] varphi_1) && (F[b,c] varphi_2)` | equivalent | equivalent | yes | {"formula": "(G[a,b] varphi_1) && (F[b,c] varphi_2)"} |
| 3 | arxiv_2604.24540:F2:D1 | `G[0,inf] (ControlLoopStart -> (F[0,12] ControlLoopFinish))` | `G[0,12ms] (ControlLoopStart -> (F[0,12ms] ControlLoopFinish))` | unparseable | - | no | {"formula": "G[0,12ms] (ControlLoopStart -> (F[0,12ms] ControlLoopFinish))"} |
| 3 | arxiv_2604.24540:F2:D2 | `G[0,inf] (ControlLoopStart -> (F[0,12] ControlLoopFinish))` | `G[0,12] ((condition_holds) -> (F[0,12] consequent_holds))` | different | weaker | no | {"formula": "G[0,12] ((condition_holds) -> (F[0,12] consequent_holds))"} |
| 4+ | W2531762107:P3:D1 | `(G[0,tau_1) p_region1) && (F[tau_2,tau_3) (p_region2 && (F[tau_4,tau_5) p_region1)))` | - | unparseable | - | no | {"formula": "(in_region_1 [tau_1]) && ((X >= tau_2) U[tau_2 - X, tau_3 - X] in_region_2) && ((X >= tau_4) U[tau_5 - X, inf] -> (in_region_1 [tau_1]))")} |
| 4+ | W2965407852:P4:D1 | `G[0,inf] ((W_i_s && !D_i_s) -> (F[0,t_1] (D_i_s \|\| !W_i_s)))` | `(A : vis(i) && !det(i,s)) -> U[0,t_1] (det(i,s) \|\| !vis(i,s))` | unparseable | - | no | {"formula": "(A : vis(i) && !det(i,s)) -> U[0,t_1] (det(i,s) \|\| !vis(i,s))"} |
| 4+ | W3007704824:F1:D1 | `G[0,inf] (alarm -> ((F[0,10] allclear) \|\| (F[10,10] shutdown)))` | `(alarm -> (exists t (G[0,10] shutdown_event[t])) && (!alarm -> (!exists t (G[0,10] shutdown_event[t])) && alarm -> (F[0,10] all_clear))))` | unparseable | - | no | {"formula": "(alarm -> (exists t (G[0,10] shutdown_event[t])) && (!alarm -> (!exists t (G[0,10] shutdown_event[t])) && alarm -> (F[0,10] all_clear))))"} |
| 4+ | W3008764564:F22:D1 | `G[0,inf] ((detect && !g_1) -> (F[0,3] g_1))` | `(C[R1] car_detected && (!G[0,3] green_light) -> (F[0,3] green_light_on))` | unparseable | - | no | {"formula": "(C[R1] car_detected && (!G[0,3] green_light) -> (F[0,3] green_light_on))"} |
| 4+ | W3008764564:P1:D1 | `G[0,inf] (searching -> (F[1,T_s] !searching))` | `G[searching] X[T_max] (searching -> (!searching \|\| X[T_max])))` | unparseable | - | no | {"formula": "G[searching] X[T_max] (searching -> (!searching \|\| X[T_max])))"} |
| 4+ | W3046650501:F8:D1 | `(F[0,inf] G[0,5] inside_B1) && (G[0,inf] !inside_B3) && (G[0,inf] !inside_C)` | `(G[0,inf] (in_B1)) && ((G[0,inf] !(in_B3) && G[0,inf] !(C_circular))) && (eventually in_B1)` | unparseable | - | no | {"formula": "(G[0,inf] (in_B1)) && ((G[0,inf] !(in_B3) && G[0,inf] !(C_circular))) && (eventually in_B1)"} |
| 4+ | W4312994663:F4:D1 | `(F[0,inf] varphi_L_1) && (G[12,17] !varphi_L_2) && (F[0,inf] varphi_L_3) && (F[8,12] varphi_L_4)` | `( (F[0,inf] in_{{L_1, L_3}}) && ! (G[12,17] in_L_2) ) U[0,inf] ((F[8,12] L_4) -> (F[12,inf] in_{{L_1, L_3, L_4}})) )` | unparseable | - | no | {"formula": "( (F[0,inf] in_{{L_1, L_3}}) && ! (G[12,17] in_L_2) ) U[0,inf] ((F[8,12] L_4) -> (F[12,inf] in_{{L_1, L_3, L_4}})) )"} |
| 4+ | W4388964848:P8:D1 | `!mu_st -> (F[0,tau_tr] G[0,tau_st] mu_st)` | `(!mu_st_satisfied) -> (exists t >= 0 such that (forall tau in [0,tau_tr] (mu_st_satisfied(t + tau)) -> mu_st_satisfied(t + tau + inf)) && (eventually (mu_st_satisfied(t + tau) until tau = tau_tr))))` | unparseable | - | no | {"formula": "(!mu_st_satisfied) -> (exists t >= 0 such that (forall tau in [0,tau_tr] (mu_st_satisfied(t + tau)) -> mu_st_satisfied(t + tau + inf)) && (eventually (mu_st_satisfied(t + tau) until tau = tau_tr))))"} |
| 4+ | W4389115883:F3:D1 | `(F[0,5] p) -> (G[6,15] !p)` | `(F[0,5] bad_happens) -> (!G[6,inf] bad_happens)` | different | weaker | no | {"formula": "(F[0,5] bad_happens) -> (!G[6,inf] bad_happens)"} |
| 4+ | W4391021338:F7:D1 | `(F[0,6] A_1) && (G[14,15] A_2) && (F[22,25] A_3)` | `(F[0,6] visit_A1 \|\| F[0,6] visit_A1_after_3) && G[7,14] stay_at_A2 && (F[22,25] visit_A3 \|\| F[22,25] visit_A3_after_11)` | different | sat_skipped | no | {   "formula": "(F[0,6] visit_A1 \|\| F[0,6] visit_A1_after_3) && G[7,14] stay_at_A2 && (F[22,25] visit_A3 \|\| F[22,25] visit_A3_after_11)" } |
| 4+ | W4404706362:F2:D1 | `(G[0,1] !b) && (G[0,inf] (a -> (G[0,10] !b)))` | `(G[0,1] !name_b) && (G[1,11] !(G[i,i+10] name_a -> name_b))` | unparseable | - | no | {"formula": "(G[0,1] !name_b) && (G[1,11] !(G[i,i+10] name_a -> name_b))"} |
| 4+ | W4406233973:F1:D1 | `(F[0,5] G[58,66] (x >= 0.05)) && (G[14,31] (x < 0.3)) && (G[45,52] (x < 0.04))` | `(F[0,inf] ((signal >= 0.05) && ((signal < 5) U[0,5] (signal >= 58) && (signal <= 66))))) && (G[0,inf] ((signal >= 14) && ((signal < 31) U[0,inf] ((signal < 0.3) && (signal >= 0))))) && (G[0,inf] ((signal >= 45) && ((signal < 0.04) U[0,inf] ((signal < 0.3) && (signal >= 0))))))}` | unparseable | - | no | {"formula": "(F[0,inf] ((signal >= 0.05) && ((signal < 5) U[0,5] (signal >= 58) && (signal <= 66))))) && (G[0,inf] ((signal >= 14) && ((signal < 31) U[0,inf] ((signal < 0.3) && (signal >= 0))))) && (G[0,inf] ((signal >= 45) && ((signal < 0.04) U[0,inf] ((signal < 0.3) && (signal >= 0))))))}"} |
| 4+ | W4413521524:F14:D1 | `(G[4,6] (x_1 >= 9)) && (F[10,12] (x_1 <= -10)) && (G[16,18] (x_1 <= -12)) && (F[22,24] (x_1 >= 13)) && (G[28,30] (x_1 <= -15))` | - | unparseable | - | no | {"formula": "G[4,6] ( (farther_from_x1(mass, x1) > dist(x1)) && G[0,inf] (dist(x1) < farther_from_x1(mass, x1)) ) && G[10,12] (F[some_time] (x1 > -10)) && G[16,18] (G[16,inf] (x1 <= -10)) && G[22,24] (G[some_time] (x1 <= -12)) && G[16,inf] (G[some_time >= 22] (x1 <= -15)) && G[16,inf] (G[t >= 20] (x |
| 4+ | arxiv_1606.06355:F6:D1 | `G[0,inf] ((F[0,40) psi_A) && (F[0,40) psi_B) && (F[0,40) psi_C))` | `(F[0,inf] in_A) && (F[40,inf] in_B) && (F[80,inf] in_C)` | different | incomparable | no | {"formula": "(F[0,inf] in_A) && (F[40,inf] in_B) && (F[80,inf] in_C)"} |
| 4+ | arxiv_2304.14886:F4:D1 | `(G[0,100] !((x - p_x < 1) && (x - p_x > -1) && (y - p_y < 1) && (y - p_y > -1))) && (F[90,100] ((x - 0 < 0.1) && (x - 0 > -0.1) && (y - 0 < 0.1) && (y - 0 > -0.1)))` | `(G[0,100] (!((< x - p_x) < 1 \|\| < y - p_y) < 1)) && (F[90,100] (\|\| (< x - 0) < 0.1 \|\| (< y - 0) < 0.1)) -> (G[0,inf] reach_origin))` | unparseable | - | no | {"formula": "(G[0,100] (!((< x - p_x) < 1 \|\| < y - p_y) < 1)) && (F[90,100] (\|\| (< x - 0) < 0.1 \|\| (< y - 0) < 0.1)) -> (G[0,inf] reach_origin))"} |
