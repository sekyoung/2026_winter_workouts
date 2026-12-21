# Low-cost hardware for practising control

This folder answers one question: which cheap, real hardware lets me try the winter plan's system-ID and control ideas on something physical, not only in simulation? Prices were checked on 2026-12-20 and change often.

**Status (2026-12-21):** TCLab ordered, due by Dec 30. Practice starts Jan 2, 2027; material and schedule in [`../tclab-practice/`](../tclab-practice/README.md).

## How it ties to the plan

Weeks 1–2 are SVD, least squares and the first PySINDy runs. On hardware that means **system identification**: excite the device, log data, fit a model by least squares or SINDy, and check it against new data. PID, LQR and MPC on the same device come later (MPC is week 8), so one device can follow the whole winter.

## Recommendations

| Pick | Device | Cost | Why | Where |
| --- | --- | --- | --- | --- |
| 1 (start here) | **TCLab** temperature control lab: Arduino Leonardo shield, two heaters, two temperature sensors | about US$40–65 | Python package `tclab` with a simulator that has the same API, so sim and real run the same code. Slow dynamics (minutes), so nothing breaks. Course material covers step tests, model ID, PID, MPC and state estimation | Amazon (brand TCLab, ships worldwide through Amazon global); [Bot'n Roll, Portugal, €63.50](https://botnroll.com/en/kits-arduino/5630-temperature-control-lab-apmonitor-tclab-complete-edu-kit.html) (out of stock 2026-12-20). Course: [Notre Dame TCLab notes](https://ndcbe.github.io/controls/tclab/00.00-tclab.html) |
| 2 (mechanical, unstable) | **Reaction-wheel pendulum, DIY**: [SimpleFOC Mini](https://simplefoc.com/simplefoc_mini_product_v1) (€12) + gimbal BLDC motor + AS5600 magnetic encoder + ESP32 + MPU6050 | about US$40–70 in parts (estimate) | An unstable, underactuated system: linearise, LQR, swing-up. Real friction and motor saturation. The open [arduino-foc-balancer](https://github.com/simplefoc/arduino-foc-balancer) and [Cubli Mini](https://github.com/SirAthos/Cubli_Mini) projects show the build | AliExpress (ships to Korea in about a week); motor drivers also at [DFRobot](https://www.dfrobot.com/product-3007.html) |
| 3 (ready-made robot) | **Pololu Balboa 32U4** balancing robot | [US$94.95](https://www.pololu.com/product/3575) + motors and wheels (total roughly US$130–150) | Quadrature encoders and a full IMU on board, so you can log states for system ID, not just tune by feel. Good docs | Pololu ships worldwide; also via distributors |

### Also found

- **AliExpress inverted-pendulum kits** (linear cart and rotary, with STM32 or Arduino, some with Simulink examples): [listing 1](https://www.aliexpress.com/i/3256802463854875.html), [listing 2](https://www.aliexpress.com/i/1005006386233443.html), [listing 3](https://www.aliexpress.us/item/3256802319022159.html). The classic textbook plant. I could not load prices; check the encoder resolution and whether the controller board is included before buying.
- **Elegoo Tumbller** balancing car: [US$84.99](https://us.elegoo.com/products/elegoo-tumbller-self-balancing-robot-car), sold out on the US store. Fine for PID tuning; less documentation for logging data.
- **M5Stack BalaC Plus**: cheap and cute, but uses 360° servos with [no encoders](https://docs.m5stack.com/en/products/sku/K038-B), so poor for system ID. Skip.
- **Ball and beam**: the ready trainer on [Lectronz is US$373](https://www.lectronz.com/products/ball-and-beam-pid-control-trainer-arduino), too much. A DIY version (servo + VL53L0X ToF sensor + Arduino) costs about US$20; see [this guide](https://shillehtek.com/blogs/news/arduino-ball-and-beam-pid-control-with-a-vl53l0x-laser-sensor-a-servo-and-a-slide-pot-setpoint).
- **Korean vendors** ([디바이스마트](https://www.devicemart.co.kr), 엘레파츠, 11번가): good for parts (MPU6050, motors, Arduino boards, delivered in a day or two), but I found no ready-made control-lab kit there. Keyestudio's [balance car kits](https://ks0193-self-balancing-car-kit.readthedocs.io/en/latest/KS0193.html) are resold by Korean shops and on AliExpress.

## Suggested path

1. Weeks 1–2: TCLab. Step test → fit a first-order-plus-dead-time model and a 2-state model by least squares → compare with the `tclab` simulator → PySINDy on the logged data.
2. Weeks 3–8: same TCLab for PID, then MPC with the identified model (lines up with the MPC week).
3. If you want a mechanical system: build the reaction-wheel pendulum in February; identify its parameters from a free-swing test, then LQR.
