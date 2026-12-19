import numpy as np
from Variables import *
from GravityForceA import *


def Phase3(Theta_Vec, Mars_Position_Vec,
           Rocket_Position_Vec):

    print("\nPHASE 3: MARS ARRIVAL ANALYSIS")


    # rocket-to-Mars displacement vector
    # r_RM = r_M - r_R

    Distance_Vec = (
        Mars_Position_Vec - Rocket_Position_Vec
    );


    # distance magnitude
    # d = sqrt(dx**2 + dy**2)

    Distance_Magnitude_Vec = np.linalg.norm(
        Distance_Vec, axis=1
    );


    # closest approach
    # d_min = min(d)

    Closest_Index = np.argmin(
        Distance_Magnitude_Vec
    );

    Closest_Distance = Distance_Magnitude_Vec[
        Closest_Index
    ];

    Closest_Angle = np.rad2deg(
    Theta_Vec[Closest_Index]
    );


    # final separation

    Final_Distance = Distance_Magnitude_Vec[-1];


    # altitude relative to Mars
    # h = d - R_Mars

    Closest_Altitude = Closest_Distance - Mars_radius;


    print("Closest distance from Mars center =",
          Closest_Distance / 1000, "km");

    print("Closest altitude relative to Mars =",
          Closest_Altitude / 1000, "km");

    print("Transfer angle of closest approach =",
          Closest_Angle, "degrees");

    print("Final separation =",
          Final_Distance / 1000, "km");


