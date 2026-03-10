# 🛡️ Automotive API Threat Monitor (AATM)
### Distributed Security Middleware for Telematics Data Integrity

[![License: GPL v3](https://img.shields.io/badge/License-GPLv3-blue.svg)](https://www.gnu.org/licenses/gpl-3.0)
![Security Focus](https://img.shields.io/badge/Focus-OWASP%20API%20Top%2010-red)

## 📌 The Problem: "Invisible" API Attacks
Modern connected cars trust API updates for GPS and status. However, traditional security (Firewalls/Tokens) cannot detect if a **valid user** sends **impossible data**. 
- **Attack 1 (BOLA):** User A tries to control User B’s car.
- **Attack 2 (Spoofing):** A hacker injects a fake location to bypass geofencing.

## 🚀 The Solution: My Multi-Layered Defense
I built a security engine that validates every API packet through two "Gatekeepers" before it reaches the vehicle's database.

### Layer 1: Identity & Authorization (BOLA Mitigation)
The engine performs a **Cross-Reference Check**. It compares the `User_ID` in the API call against a "Digital Twin" registry. 
- **Logic:** `If Request.User != Asset.Owner -> REJECT`
- **Impact:** Stops horizontal privilege escalation (Unauthorized access).

### Layer 2: Heuristic Physics Validation (HPV)
The engine calculates the "Physical Plausibility" of the movement. If a car moves from LA to NYC in 60 seconds, the API call is mathematically a lie.



**The Math (Haversine Formula):**
We calculate the distance $d$ between coordinates $(lat_1, lon_1)$ and $(lat_2, lon_2)$:
$$d = 2r \arcsin\left(\sqrt{\sin^2\left(\frac{\Delta lat}{2}\right) + \cos(lat_1) \cos(lat_2) \sin^2\left(\frac{\Delta lon}{2}\right)}\right)$$

**The Threshold:**
If the calculated speed ($Distance / Time$) exceeds **150 mph**, the system flags a **Telemetry Injection Attack**.

---

## 🛠️ How This Project Works 

### 1. The Data (`telematics_logs.csv`)
This file contains mock API traffic, including:
- ✅ **Valid Packets:** Normal driving data.
- 🛑 **BOLA Attack:** `ATTACKER_X` trying to access `CAR_001`.
- 🛑 **Spoof Attack:** A "teleportation" jump to New York.

### 2. The Engine (`detector.py`)
Run the script to see the monitor in action:
```bash
⚖️ Intellectual Property & License
Copyright (c) 2026 Ayyavari Vamshi Krishna All rights reserved.

This project is protected under the GNU General Public License v3.0.

The unique combination of BOLA identity mapping and Haversine-based velocity thresholds for automotive API security is the proprietary logic of the author. This repository is for demonstration and peer-review only. Commercial redistribution or unauthorized "white-labeling" of the core detection algorithms is restricted.
