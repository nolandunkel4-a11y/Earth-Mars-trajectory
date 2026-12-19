import numpy as np
import importlib
import Variables

importlib.reload(Variables)

from Variables import *
from GravityForceA import *
from Phase1 import Phase1
from Phase2 import Phase2
from Phase3 import Phase3
from Visualization import *

# PHASE 1: EARTH LAUNCH ANALYSIS

# Final_Rocket_Velocity, Total_Mechanical_Energy = Phase1();


# PHASE 2: IDEALIZED INTERPLANETARY TRANSFER

print("\nRunning independent idealized transfer model.");

# initial planetary orbital angles (degrees)

Earth_Angle = float(input(
    "Enter Earth's initial orbital angle (degrees): "
)) % 360;

Mars_Angle = (Earth_Angle + Ideal_Phase_Angle) % 360;

print("Earth initial angle =", Earth_Angle);
print("Mars initial angle =", Mars_Angle);

(
    Theta_Vec,
    Earth_Position_Vec,
    Mars_Position_Vec,
    Rocket_Position_Vec

) = Phase2(Earth_Angle, Mars_Angle);


# PHASE 3: MARS ARRIVAL ANALYSIS

Distance_Vec = Phase3(
    Theta_Vec,
    Mars_Position_Vec,
    Rocket_Position_Vec
);


# GRAPHICAL REPRESENTATION

Plot_Trajectory(
    Earth_Position_Vec,
    Mars_Position_Vec,
    Rocket_Position_Vec
);
