# DC Gear Motor Position Control Using a PID Controller

A Simulink model that turns the shaft of a 12 V gear motor to an angle typed on a 4×4 keypad and holds it there under load. This is a simulation; no hardware was built.

![Simulink run: the keys pressed, the typed angle and the shaft angle with a load after 5 seconds](Simulink%20result.png)

## How it works

![The Simulink model: keypad, PID controller, motor and encoder](Simulink%20model.png)

- **Keypad:** the model presses the keys 1, 2, C (clear), 9, 5, B (delete), 0 and E (enter). A decoder builds the angle from them, here 90°.
- **Controller:** Kp = 14, Ki = 12, Kd = 1.4. The angle is measured every 10 ms, so 100 times per second.
- **Integral part:** it only works within 20° of the target and is limited. This keeps the overshoot small after long moves.
- **Derivative part:** it uses the measured angle instead of the error, so a new target causes no spike in this part. A filter smooths the 1° steps of the encoder.
- **Output:** limited to ±255, like an 8-bit PWM signal, and converted to ±12 V.
- **Motor:** calculated from resistance, inductance, torque constant, inertia and friction.

## Result

| 90° move, load of 0.6 N·m after 5 s | |
|---|---:|
| Overshoot | 2.2% |
| Within ±3° of the target | 0.55 s after Enter |
| Error before the load | 0.00° |
| Final error with the load | 0.00° |
| Largest error in the last second | 1.00° |

The angles come from the encoder, which measures in steps of 1°.

## Why PID

| Controller | Phase margin | Overshoot | Peak error after the load |
|---|---:|---:|---:|
| P (Kp = 14) | 30.3° | 41.2% | 4.06° |
| PI (Kp = 14, Ki = 12) | 25.5° | 51.8% | 3.84° |
| PID (Kp = 14, Ki = 12, Kd = 1.4) | 75.3° | 9.1% | 2.61° |

These values come from the linear model, without limits. In the Simulink model the overshoot of the PID controller is only 2.2%, because the integral part waits until the shaft is close to the target.

## Run it

1. Open MATLAB with Simulink. MATLAB Online is enough.
2. Put `build_simulink_model.m` in the current folder and run it.

The script builds the model `DC_Motor_PID_Position`, simulates 8 seconds, draws two figures and prints the results. For other gains, change `Kp`, `Ki` and `Kd`. For another angle, change `seq`: it holds the row and column of every key, and `KEYMAP` shows which key is where.

## Limits

The model has no static friction. The shaft therefore moves back and forth by one encoder step around the target.

## More

- Full report: [PDF, 16 pages](https://talukderfahim.github.io/DC%20Gear%20Motor%20Position%20Control%20Using%20a%20PID%20Controller.pdf)
- Group project by four students. Their names are in the report. The code belongs to the whole group, so please ask before you use it.
- All my projects: https://talukderfahim.github.io/
