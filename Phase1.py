import numpy as np
from Variables import *
from GravityForceA import *


def Phase1():

    print("\nPHASE 1: EARTH LAUNCH ANALYSIS")


    # previously calculated stage work (J)

    Work_vec = np.array([
        9.86084722e11,
        1.16874462e11,
        -8.71568712e8
    ]);


    # total work
    # W_total = W_1 + W_2 + W_3

    Total_Work = np.sum(Work_vec);


    # approximate kinetic energy
    # KE = W_total

    Available_Kinetic_Energy = Total_Work;


    # approximate final launch velocity
    # v = sqrt(2*KE/m)

    Final_Rocket_Velocity = np.sqrt(
        2 * Available_Kinetic_Energy / M_RocketFinal
    );


    # final launch radius
    # r = R_E + h

    Final_Launch_Radius = Earth_radius + 3.2e5;


    # escape velocity
    # v_escape = sqrt(2*G*M_E/r)

    Earth_Escape_Velocity = V_Escape(
        M_Earth,
        Final_Launch_Radius
    );


    # gravitational potential energy
    # U = -G*M_E*m/r

    Final_Potential_Energy = U_g(
        M_Earth,
        M_RocketFinal,
        Final_Launch_Radius
    );


    # total mechanical energy
    # E = KE + U

    Total_Mechanical_Energy = (
        Available_Kinetic_Energy
        + Final_Potential_Energy
    );


    print("Stage work =", Work_vec, "J");

    print("Total work =", Total_Work, "J");

    print("Approximate launch speed =",
          Final_Rocket_Velocity, "m/s");

    print("Earth escape velocity =",
          Earth_Escape_Velocity, "m/s");

    print("Total mechanical energy =",
          Total_Mechanical_Energy, "J");


    if Total_Mechanical_Energy < 0:

        print("Predicted trajectory is bound to Earth.");

    else:

        print("Predicted trajectory is unbound.");


    return Final_Rocket_Velocity, Total_Mechanical_Energy
