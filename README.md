# RangeBlock (Python / Pygame)

RangeBlock is a simple 2D interactive game built with **Python** using the **Pygame** library.  
The player can move using the arrow keys, and the character will bounce when colliding with walls/obstacles.  
This project applies **Object-Oriented Programming (OOP)** principles and modular file structure to support clean, reusable, and maintainable code.

---

## Features
- Player movement using arrow keys (↑ ↓ ← →)
- Collision detection with walls (player bounces after hitting a wall)
- Level layout controlled by the `LEVEL` variable in `game.py`
- Modular program structure separated into multiple Python files/classes

---

## File Structure
- `game.py` → main game loop, window setup, and wall/level layout
- `Character.py` → `Player` class (movement + collision logic)
- `Controller.py` → keyboard input controller (movement + exit handling)
- `Obstacle.py` → `Obstacle` class + helper functions for borders/walls
- `Coin.py` → `Coin` class (collectible logic)
- `Door.py` → `Door` class (locked/unlocked door logic)

---

## Installation
Make sure you have **Python 3** installed.

1. (Optional) Create a virtual environment:
   ```bash
   python -m venv venv


if open in windows: 

venv\Scripts\activate

if open in Mac/Linux: 

source venv/bin/activate


for iInstall dependencies:

pip install -r requirements.txt


to run it, run file python game.py
