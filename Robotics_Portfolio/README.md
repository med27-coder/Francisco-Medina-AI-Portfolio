# **Raspberry Pi Car 5 – Robotics Portfolio**

Hello! My name is **Francisco Medina**, and I am currently a student in the
**Artificial Intelligence & Robotics (ITAI 1370)** program. My academic focus
centers on how intelligent systems perceive and interact with the physical world
through **sensors, actuators, embedded computing, and autonomous control**.

This repository documents my complete development process for the **Raspberry Pi Car 5**,
a hands‑on robotics project designed to strengthen my skills in:

- **Python programming**
- **Linux and system configuration**
- **Computer vision and sensor integration**
- **Hardware–software interaction for real‑world robotics**

---

## **Project Overview**

This repository serves as the full development portfolio for my Raspberry Pi Car 5 build.  
It includes:

- **Setup and configuration guides** for the Raspberry Pi Car 5 and Robot HAT controller
- **Module‑by‑module documentation**, including experiments, testing scripts, and results
- **Final project development**, lessons learned, and planned future improvements

The goal of this project is to demonstrate the complete lifecycle of building and
programming a functional robot—from initial hardware setup, to movement and sensor testing,
to more advanced features such as:

- **Camera streaming and control**
- **Ultrasonic distance sensing**
- **Autonomous steering logic**
- **Real‑time decision‑making**

---

## **Purpose of This Repository**

This GitHub repository acts as:

- **A technical archive** of my robotics work
- **A reference** for future embedded AI and robotics projects
- **A showcase** of my growing skills in robotics engineering, embedded systems, and applied AI

---

## **My Role**

The three presentations were made with my classmate Michael Garcia. They do not split the work by person, so instead of claiming specific parts, this lists what the project taught me:

- **The Raspberry Pi 5 as a robot's brain:** its quad-core ARM CPU, memory, storage, and the 40-pin GPIO header that connects it to hardware.
- **The Robot HAT:** how one expansion board drives DC motors and steering servos with PWM, reads sensors over I2C, SPI and UART, and powers the Pi from one battery.
- **The sense, plan, act loop:** sensors feed perception, perception feeds planning, and planning sends commands to the motors.
- **Perception from sensors:** ultrasonic distance from echo timing, line sensors for left, center or right, and camera vision with OpenCV, all turned into numbers the robot can act on.
- **Planning and control:** rule-based decisions (stop or turn when an obstacle is closer than a set distance) and finite state machines, within the limits of battery life, sensor accuracy and onboard compute.

## **Files**

| File | Description |
| --- | --- |
| [`RaspberryPiCar5-FM.pptx`](./RaspberryPiCar5-FM.pptx) | The Raspberry Pi 5: specifications, board layout, performance and connectivity |
| [`Robot_HAT_FM_MG.pptx`](./Robot_HAT_FM_MG.pptx) | The Robot HAT expansion board: features, how it works with the Pi 5, applications |
| [`Picar Robot 5, understanding the journey.pptx`](./Picar%20Robot%205,%20understanding%20the%20journey.pptx) | The PiCar robot's design: goals, system architecture, perception, planning and control |
