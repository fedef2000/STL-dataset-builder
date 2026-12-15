# Test set

Descriptions of set 1 kept out of training (step 10, `src/dataset/testset.py`): drawn by class of formula (the same up to renaming, or near, for the comparator), about 30 of complexity 1, 25 of complexity 2, 25 of complexity 3, 15 of complexity 4+ (complexity: operators in the pattern). Classes with more than 5 descriptions are never drawn. Seed 20261207; the draw is frozen in `selection.json`.

## Size

| Complexity | Set 1 descriptions | Set 1 classes | In the test: descriptions | classes | formulas | paraphrases | share of set 1 |
|---|---|---|---|---|---|---|---|
| 1 | 326 | 126 | 30 | 24 | 30 | 176 | 9% |
| 2 | 99 | 70 | 25 | 23 | 24 | 139 | 25% |
| 3 | 93 | 68 | 25 | 23 | 24 | 141 | 27% |
| 4+ | 52 | 48 | 15 | 15 | 15 | 88 | 29% |
| all | 570 | 312 | 95 | 85 | 93 | 544 | 17% |

Never drawn (10 classes with more than 5 descriptions, 200 descriptions): `G[t_1,t_2] varphi` (49); `F[t_1,t_2] varphi` (49); `p U[a,b] q` (43); `G[0,t] phi_1` (12); `F[0,t] phi_1` (11); `G[0,inf] (detect -> (F[0,x] g_1))` (9); `G[0,inf] varphi` (9); `G[0,inf] (heavyBraking -> (F[0,10] airbag))` (6); `G[0,T] !p` (6); `G[t_1,t_2] F[t_3,t_4] mu_y` (6)

## Domain

| Complexity | generic | specific |
|---|---|---|
| 1 | 18 | 12 |
| 2 | 10 | 15 |
| 3 | 11 | 14 |
| 4+ | 4 | 11 |

Set 1 as a whole: 356 generic, 214 specific.

## Alternatives

Descriptions with other accepted formulas (`alternatives.jsonl`, written by hand): 2 of the test, 6 paraphrases.

| id | formula | alternatives |
|---|---|---|
| W1511164163:F5:D1 | `G[90,200] ((82 < V_R) && (V_R < 88))` | `G[90,200] ((0.82 < V_R) && (V_R < 0.88))` |
| W4290087497:F2:D1 | `G[2,4] ((x_0 - x_1 >= 4) -> (F[3,10] (x_0 - x_1 <= -3)))` | `G[2,4] ((x_0 - x_1 >= 4) -> (F[3,13] (x_0 - x_1 <= -3)))` |
| W1511164163:F5:D1:A1 | `G[90,200] ((82 < V_R) && (V_R < 88))` | `G[90,200] ((0.82 < V_R) && (V_R < 0.88))` |
| W1511164163:F5:D1:A2 | `G[90,200] ((82 < V_R) && (V_R < 88))` | `G[90,200] ((0.82 < V_R) && (V_R < 0.88))` |
| W1511164163:F5:D1:A3 | `G[90,200] ((82 < V_R) && (V_R < 88))` | `G[90,200] ((0.82 < V_R) && (V_R < 0.88))` |
| W1511164163:F5:D1:A4 | `G[90,200] ((82 < V_R) && (V_R < 88))` | `G[90,200] ((0.82 < V_R) && (V_R < 0.88))` |
| W1511164163:F5:D1:A5 | `G[90,200] ((82 < V_R) && (V_R < 88))` | `G[90,200] ((0.82 < V_R) && (V_R < 0.88))` |
| W1511164163:F5:D1:A6 | `G[90,200] ((82 < V_R) && (V_R < 88))` | `G[90,200] ((0.82 < V_R) && (V_R < 0.88))` |

## The descriptions

| Complexity | id | formula | description |
|---|---|---|---|
| 1 | W1991698050:F2:D1 | `F[1,2) (q_1 > 0.4)` | iff there exists time t such that 1 <=t < 2 and q1(t) > 0.4 |
| 1 | W2048178754:F1:D1 | `F[0,1) varphi` | varphi will be true within one time unit in the future |
| 1 | W2280377303:F1:D1 | `F[3,4] varphi` | varphi will hold within 3 to 4 time units in the future |
| 1 | W2956034981:F2:D1 | `F[1,2) (x_1 > 0.4)` | there exists time t such that 1 <=t < 2 and x1(t) > 0.4 |
| 1 | W3199845923:F1:D1 | `F[0,5] (r_x >= 3)` | r_x must achieve a value of at least 3.0 within 5 seconds |
| 1 | W4312994663:F1:D1 | `F[0,5] varphi_B` | Visit B in 5 sec |
| 1 | W4318812138:F1:D1 | `F[3,4] pi` | means the logical predicate pi is satisfied somewhere in the time interval [3,4]. |
| 1 | W4362469730:F3:D1 | `F[0,6] (x_4 <= 10)` | number of vehicles at link 4 is eventually below 10 before deadline d = 6 |
| 1 | W4386889431:F30:D1 | `F[0,10] (x < 5)` | the value of x shall be lower than 5 at some point within the interval [0,10]s |
| 1 | W4402366853:F7:D1 | `F[0,10] (v < 2)` | There must exist a time point in the next 10 time units, at which the velocity of the car will be less than 2 |
| 1 | W4411552192:F2:D1 | `F[0,200] (speed > 0.5)` | the AV must not stop on the road (i.e. F[0,200] (speed > 0.5)) |
| 1 | W7167737389:F2:D1 | `F[0,10] (x < 10)` | eventually within the next 10 time steps, the signal xfalls below 10 |
| 1 | arxiv_2512.06973:F10:D1 | `F[2,5] Reg_2` | and Reg_2 within [2,5] |
| 1 | arxiv_2609.34270:F1:D1 | `F[0,30] p_goal` | requires the robot to reach the goal within 30 seconds |
| 1 | arxiv_cs_0702120:F1:D1 | `F[3,4] varphi` | varphi will hold within 3 to 4 time units from now |
| 1 | W2962741219:P1:D1 | `G[0,tau] (x < pi)` | Always between time 0 and some unspecified time tau, the signal x is less than some value pi |
| 1 | W3010683210:F1:D1 | `G[0,5] (x > 20)` | For all times between 0 and 5, x is greater than 20 |
| 1 | W4386889431:F26:D1 | `G[0,15] (altitude > 0)` | Within the interval [0,15] s, the altitude shall be higher than 0. |
| 1 | W4414808100:F4:D1 | `G[30,630] (theta <= 14.2)` | From 30 to $630\sec$, theta must remain below 14.2. |
| 1 | W7140135260:F1:D1 | `G[600,700] (x <= 200)` | requires that within any time window of length between 600 and 700 time units, the blood sugar level never exceeds 200 |
| 1 | arxiv_1606.06355:F1:D3 | `G[0,4) psi` | all positions should stay inside the square within the timeframe of 0 to 4 |
| 1 | arxiv_1606.06355:F3:D1 | `G[0,4) psi` | all positions should stay inside the square within the timeframe of 0 to 4 |
| 1 | W2797213222:F2:D1 | `G[2,inf] (x >= 10)` | after time 2, x should always be greater than 10 |
| 1 | W2965407852:F2:D1 | `G[2,inf] (y >= 10)` | after time 2 time units, y should always be greater than 10 |
| 1 | W7123348934:F3:D1 | `G[0,inf] (x_1 < 2)` | We may impose x_1 to remain below 2.0 pmol |
| 1 | arxiv_2411.00117:F3:D1 | `true U[5,5] a` | an event a occurs exactly after 5 time units |
| 1 | W2952283602:F1:D1 | `a U[0,2) b` | words that have a letter b with time stamp < 2 where this b is preceded only by a string of letters a |
| 1 | W3010683210:F3:D1 | `(x == 1) U[0,5] (y > 10)` | For some time ̄t between 0 and 5, y is larger than 10. For all times before this time, i.e. for times between 0 and ̄t, x is equal to 1 |
| 1 | W4287819372:F1:D1 | `(sigma_1 > 5) U[0,10] (sigma_2 < 0.2)` | the car velocity should be greater than 5 before the battery level drops below 0.2 within 10 time units |
| 1 | W4390396230:F7:D1 | `brake U[0,2] no_obstacle` | brake should be triggered until within 2 secs the vehicle has no obstacle in an unsafe distance |
| 2 | arxiv_2304.03849:F1:D1 | `!(true U[0,2] (\|s\| > 2))` | \forall t' in [t,t+2], \|s(t')\| <= 2 |
| 2 | arxiv_2609.33287:F12:D1 | `F[0,2] (at_zone -> planner_active)` | At some point within the closed interval [0, 2] seconds from time 0, without being triggered by any event, if vehicle at parking approach zone is active, then parking planner active holds. |
| 2 | arxiv_2207.00627:F20:D1 | `F[0,20] (lampOn \|\| fireOn)` | In the next 20 seconds, the lamp should be on or the fire should be on |
| 2 | W2221585980:F13:D1 | `F[0,30] G[0,10] (speed > 100)` | at some point in the first 30 seconds, the vehicle speed will go over 100 and stay above for 10 seconds |
| 2 | W2941720440:F3:D1 | `F[0,5] G[0,10] (sigma_1 > 0)` | sigma_1 must become positive within 5 units of time in the future and stay positive for 10 steps after that |
| 2 | W2962741219:F4:D1 | `F[0,1] G[0,2] (x > 1)` | there exists t_1 such that 0 <= t_1 <= 1, and for all time t_1 <= t <= t_1 + 2, x > 1 |
| 2 | W3181989132:F13:D1 | `F[0,2] G[0,8] (\|x\| < 0.3)` | from some time within the first 2 time units, x settles in the region [-0.3,0.3] for 8 time units |
| 2 | W4391020624:F7:D1 | `F[20,42] G[0,3] gamma_C` | After k = 20 and before k = 45, it should stay in CHANGER continuously for at least 3 time steps to charge. |
| 2 | arxiv_2603.06947:F1:D1 | `F[0,10] G[0,5] (S >= alpha)` | in the next 10 time steps, there exists some time t in [0,10] such that S >= alpha always holds true between [t,t + 5] |
| 2 | arxiv_2604.12092:F1:D1 | `F[0,10] G[0,2] (y >= 5)` | y must become greater than or equal to 5 within 11 time steps and remain greater than or equal to 5 for 3 time steps (here t = 0 counts as the first time step) |
| 2 | arxiv_2604.14440:F3:D1 | `F[100,200] G[0,300] (x < 0)` | situations where at some time point (in this example, between the $100^{th}$ step and the $200^{th}$ step) the cart continuously stays in the region with x < 0 for some time (in this example, for 300 successive steps) |
| 2 | W4404278136:F6:D1 | `G[0,20] !b` | no b occurs within 20 ms |
| 2 | arxiv_2607.18731:F1:D1 | `G[55,75] !Danger_Zone` | The timed-safety specification (varphi_4) confirms that the UAV strictly avoids the temporary danger zone during [55,75] s |
| 2 | W1511164163:F5:D1 | `G[90,200] ((82 < V_R) && (V_R < 88))` | the fraction of repressors stabilises from time 90 to 200 at between 82% and 88% |
| 2 | W3024720992:P1:D1 | `G[0,tau] ((x > c_1) && (y < c_2))` | Always for the first tau seconds, the trace x is greater than some value c_1 and the signal y is less than c_2 |
| 2 | W4386889431:F27:D1 | `G[30,35] ((87 <= pressure) && (pressure <= 87.5))` | The pressure shall remain between 87.5 and 87 within [30,35] s. |
| 2 | arxiv_2601.13743:F2:D1 | `G[0,30] ((speed < 90) && (RPM < 4000))` | during [0,30], speed should always be less than 90 and RPM should be always less than 4000 |
| 2 | arxiv_2609.33287:F11:D1 | `G[0,2] (at_zone -> planner_active)` | Throughout the first 2 seconds ([0, 2], both endpoints included), whenever vehicle at parking approach zone is active, parking planner active must hold. |
| 2 | W2531762107:P9:D1 | `G[0,tau_1) F[0,tau_2) phi_t1` | during the next tau_1 time units, phi_t1 is performed at least once in every tau_2 time units |
| 2 | arxiv_2609.33287:F7:D1 | `G[0,inf] (service_brake && parking_brake)` | At all times, both the service brake and the spring-applied parking brake are available. |
| 2 | arxiv_2609.33287:F8:D1 | `G[0,inf] (service_brake && parking_brake)` | At all times, both the service brake and the spring-applied parking brake shall be available. |
| 2 | W2470448410:F6:D1 | `G[0,inf] (phi -> psi)` | the quadrotor needs to fly low if the battery state is low |
| 2 | W2470448410:F6:D2 | `G[0,inf] (phi -> psi)` | anytime the quadrotor flies above the threshold then it means that there is sufficient battery reserve |
| 2 | W3008764564:F16:D1 | `G[0,inf] (g_1 U[0,inf] a_1_g)` | expressing that traffic light 1 stays green until it eventually changes to amber after green |
| 2 | W2233433391:F2:D1 | `G[0,inf] F[0,10] green` | The green region is periodically visited with at most 10 time units between two consecutive visits |
| 3 | W2571592482:F5:D1 | `!F[0,100] G[0,1] (FuelFlowRate == 0)` | The fuel flow rate should not be 0 for more than 1 sec within the next 100 sec period. |
| 3 | W1935692274:F1:D1 | `(G[0,2] mu_1) && (F[0,3] mu_2)` | requires that mu_1 is always true between time zero and two, and, mu_2 is eventually true between time zero and three |
| 3 | W2626784874:P4:D1 | `(G[t_1,t_2] varphi_1) && (F[t_2,t_3] varphi_2)` | varphi_1 must hold for all times between t_1 and t_2 and varphi_2 must occur at some point between t_2 and t_3 in order for the formula varphi_3 to be satisfied |
| 3 | W4311273059:F1:D1 | `(G[0,10] (PACE_COUNT <= 15)) && (F[0,10] (PACE_COUNT >= 8))` | the number (PACE COUNT) of pacing within the time interval [0, 10]s shall be (a) lower than 15 across the all interval [0, 10]s, and (b) to eventually become greater than 8 |
| 3 | arxiv_2305.09116:P5:D1 | `(G[a,b] varphi_1) && (F[b,c] varphi_2)` | varphi_1 must be True at all time points in [a,b] and varphi_2 must be True at some time point in [b,c]. |
| 3 | W2221585980:F17:D1 | `(F[0,40] (speed > 100)) -> (F[0,30] (rpm > 3000))` | if, within 40 seconds, the vehicle speed is above 100 then within 30 seconds from time 0, the engine speed should be over 3000 |
| 3 | W2972234768:F2:D1 | `(G[0,30] (RPM <= 4000)) && (G[0,30] (Speed <= 100))` | RPM must always be less than 4000 and Speed must always be less than 100 between time 0 and 30 seconds |
| 3 | W4312828861:F1:D1 | `F[10,20] ((G[0,5] (x >= 0)) U[0,inf] (y <= 0))` | between 10--\SI{20}{s} from now, x must be positive for \SI{5}{s} before y becomes negative |
| 3 | W4362469730:F5:D1 | `F[0,6] ((x_3 <= 10) && (x_4 <= 10) && (x_5 <= 10))` | number of vehicles at links 3, 4, and 5 are eventually below 10 before d = 6 |
| 3 | W1511164163:P1:D1 | `F[0,T] G[0,T_1] F[0,T_2] (X_i >= th_high)` | between time [0,T] the system stabilises for T_1 time units in a state in which F[0,T_2] X_i >= th_high holds, i.e. a state such that protein X_i is always found above th_high within additional T_2 time units |
| 3 | W2724829812:F9:D1 | `F[0,inf] (on && (F(0,5] on))` | then there is an instant when ‘on’ is pressed, and then it is pressed again before 5 time units |
| 3 | W3046650501:F12:D1 | `F[0,inf] G[0,1] ((s > 0.4) && (s < 0.6))` | the model achieves desired long-term behavior phi = F G[0,1] (s > 0.4 && s < 0.6) despite having access to only short-term behaviors during training |
| 3 | W4293399542:F16:D1 | `F[0,inf] G[0,inf] !b` | from some point onwards, we will never see b again |
| 3 | W4290087497:F2:D1 | `G[2,4] ((x_0 - x_1 >= 4) -> (F[3,10] (x_0 - x_1 <= -3)))` | between 2 and 4 s, whenever x0 -x1 >=4, x0 -x1 <=-3 holds within 10 s after 3 s |
| 3 | W2221585980:F5:D1 | `G[0,40] ((dist < d) -> (G[0,20] (v < v_max)))` | If distance to the target region is smaller than a certain threshold d, then for then next 20 seconds, the speed should not exceed v_max. Formally, assuming that the operation time is 40 seconds |
| 3 | W2221585980:F8:D1 | `G[0,5] ((speed > 100) -> (G[0,5] (rpm > 4000)))` | whenever within the first 5 seconds, the vehicle speed goes over 100, then from that moment on, the engine speed (rpm), for the next 5 seconds, should always be over 4000 |
| 3 | W2549790574:F36:D1 | `G[0,30] ((speed > 100) -> (G[0,40] (rpm > 4000)))` | whenever within the first 30 seconds, vehicle speed goes over 100, then from that moment on, the engine speed (rpm), for the next 40 seconds, should always be above 4000 |
| 3 | W3206558114:F2:D1 | `G[0,inf] !((d_h < 500) && (d_v < 100))` | for all time, the horizontal separation d_h and the vertical separation d_v between two aircraft shall not be simultaneously less than 500 feet and 100 feet, respectively |
| 3 | W3166517978:F1:D1 | `G[0,inf] (p -> (true U[0,5] q))` | globally, whenever p holds, q follows in at most 5 units of time |
| 3 | W2965407852:F3:D1 | `G[0,inf] ((y <= -10) -> (F[0,2] (y >= 10)))` | whenever y drops below -10, then within 2 time units y should rise above 10 |
| 3 | W4412953666:F16:D1 | `G[0,inf] (ReqNewGear -> (F[150,1205] NewGear))` | requires the gear controller to change gear within 150 ms to 1205 ms after a shift request |
| 3 | arxiv_2604.24540:F2:D1 | `G[0,inf] (ControlLoopStart -> (F[0,12] ControlLoopFinish))` | upon ControlLoopStart System shall within 12 milliseconds satisfy ControlLoopFinish |
| 3 | arxiv_2604.24540:F2:D2 | `G[0,inf] (ControlLoopStart -> (F[0,12] ControlLoopFinish))` | if the condition holds in one state, then the consequent must hold within the next twelve states (assuming that state transitions correspond to a millisecond of time passing) |
| 3 | W4403799341:P3:D1 | `G[0,inf] (P -> (G[0,k] Q))` | if P holds Q must hold during k time units since P became true. |
| 3 | W2233433391:F4:D1 | `G[0,inf] F[0,5] (green && red)` | agents 1 and 2 will periodically simultaneously visit the green and the red region, respectively, with at most 5 time units between two consecutive visits |
| 4+ | W4388964848:P8:D1 | `!mu_st -> (F[0,tau_tr] G[0,tau_st] mu_st)` | if the system is not stabilizing (mu_st not satisfied), then it should eventually stabilize, {\em i.e.}, after at most tau_tr seconds, mu_st should remain true for at least tau_st seconds |
| 4+ | W2531762107:P3:D1 | `(G[0,tau_1) p_region1) && (F[tau_2,tau_3) (p_region2 && (F[tau_4,tau_5) p_region1)))` | the person is in region 1 for tau_1 time units and arrives in region 2 sometime between tau_2 and tau_3 time units, then sometime between tau_4 and tau_5 time units \textcolor{black}{later} the person comes back to region 1 |
| 4+ | arxiv_2304.14886:F4:D1 | `(G[0,100] !((x - p_x < 1) && (x - p_x > -1) && (y - p_y < 1) && (y - p_y > -1))) && (F[90,100] ((x - 0 < 0.1) && (x - 0 > -0.1) && (y - 0 < 0.1) && (y - 0 > -0.1)))` | for 100 time steps, the horizontal and vertical distance away from an obstacle located at $(p_x,p_y)'$ cannot be less than 1m at the same time, and the robot must reach the origin eventually within 0.1m over the last 10 time steps |
| 4+ | W4406233973:F1:D1 | `(F[0,5] G[58,66] (x >= 0.05)) && (G[14,31] (x < 0.3)) && (G[45,52] (x < 0.04))` | eventually within [0,5], always within [58,66], the signals should be larger than or equal to 0.05, and always within [14,31], the signals should be smaller than 0.3, and always within [45,52], the signals should be smaller than 0.04 |
| 4+ | W4391021338:F7:D1 | `(F[0,6] A_1) && (G[14,15] A_2) && (F[22,25] A_3)` | The control objective of the robot is to visit region A_1 at least once between instants 0 to 6 (from 0s to 3s), always stay at region A_2 between instants 14 to 15 (from 7s to 7.5s) and finally reach region A_3 at least once between instants 22 to 25 (from 11s to 12.5s) |
| 4+ | W4413521524:F14:D1 | `(G[4,6] (x_1 >= 9)) && (F[10,12] (x_1 <= -10)) && (G[16,18] (x_1 <= -12)) && (F[22,24] (x_1 >= 13)) && (G[28,30] (x_1 <= -15))` | the mass is required to always reach a position farther from x1 = 9 between t = 4 and t = 6; then within t ∈[10, 12] eventually to be placed in x1 <=-10; later, always within t = 16 and t = 18 to a position at x1 <=-12; then, eventually reach beyond x1 = 13 between t ∈[22, 24]; and during the last two seconds to be always positioned at x1 <=-15 |
| 4+ | W4312994663:F4:D1 | `(F[0,inf] varphi_L_1) && (G[12,17] !varphi_L_2) && (F[0,inf] varphi_L_3) && (F[8,12] varphi_L_4)` | The robot end-effector must visit regions {L_1, L_3} at any time, avoid region L_2 during (12,17) seconds and visit a new region L_4 during the time interval (8,12) seconds. |
| 4+ | W4389115883:F3:D1 | `(F[0,5] p) -> (G[6,15] !p)` | if something bad happens within first 5 time steps then nothing bad would happen between time interval [6 - 15] |
| 4+ | W3046650501:F8:D1 | `(F[0,inf] G[0,5] inside_B1) && (G[0,inf] !inside_B3) && (G[0,inf] !inside_C)` | the robot eventually needs to stay inside the orange box (B1) for five time steps, and never enter the green box (B3) nor the blue circular region (C) |
| 4+ | W4404706362:F2:D1 | `(G[0,1] !b) && (G[0,inf] (a -> (G[0,10] !b)))` | there is no "b" in the first unit of time and no "a" is followed by a "b" within ten units of time |
| 4+ | W2965407852:P4:D1 | `G[0,inf] ((W_i_s && !D_i_s) -> (F[0,t_1] (D_i_s \|\| !W_i_s)))` | it is always true that for any time when object i is visible and not detected by sensor s, then there exists a time instant between 0 and t_1 that object i is either detected or it should be invisible to the sensor |
| 4+ | W3008764564:F22:D1 | `G[0,inf] ((detect && !g_1) -> (F[0,3] g_1))` | if the car detection sensor on road R1 detects a car and the traffic light is not green then it will be green within 3 time units |
| 4+ | arxiv_1606.06355:F6:D1 | `G[0,inf] ((F[0,40) psi_A) && (F[0,40) psi_B) && (F[0,40) psi_C))` | enter regions A, B and C every 40 time steps |
| 4+ | W3007704824:F1:D1 | `G[0,inf] (alarm -> ((F[0,10] allclear) \|\| (F[10,10] shutdown)))` | an alarm is followed by a shutdown event in exactly 10 time units unless all clear is sounded first |
| 4+ | W3008764564:P1:D1 | `G[0,inf] (searching -> (F[1,T_s] !searching))` | If the robot is searching then there is a maximum amount of time it can stay searching. |
