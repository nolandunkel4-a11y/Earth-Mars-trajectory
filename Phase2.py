import numpy as np
from Variables import *
from GravityForceA import *


def Phase2(Earth_Angle, Mars_Angle):

    print("\nPHASE 2: INTERPLANETARY TRANSFER");


    # convert degrees to radians
    # theta_rad = theta_deg*pi/180

    Earth_Angle = np.deg2rad(Earth_Angle);
    Mars_Angle = np.deg2rad(Mars_Angle);


    # initial planetary positions
    # x = r*cos(theta)
    # y = r*sin(theta)

    Earth_Position = R_Sun2Earth * np.array([
        np.cos(Earth_Angle),
        np.sin(Earth_Angle)
    ]);

    Mars_Position = R_Sun2Mars * np.array([
        np.cos(Mars_Angle),
        np.sin(Mars_Angle)
    ]);


    # transfer orbit semi-major axis
    # a = (r_E + r_M)/2

    Transfer_Orbit_Radius = (
        R_Sun2Earth + R_Sun2Mars
    )/2;


    # transfer orbit eccentricity
    # e = (r_M - r_E)/(r_M + r_E)

    Eccentricity = (
        (R_Sun2Mars - R_Sun2Earth)
        / (R_Sun2Mars + R_Sun2Earth)
    );


    # theoretical transfer duration
    # T = pi*sqrt(a**3/Mu_Sun)

    Transfer_Time = np.pi * np.sqrt(
        Transfer_Orbit_Radius**3 / Mu_Sun
    );


    # angular position vector (radians)

    Num_Steps = 1000;

    Theta_Vec = np.linspace(0, np.pi, Num_Steps);


    # polar equation of an ellipse
    # r = a*(1-e**2)/(1+e*cos(theta))

    Radius_Vec = (
        Transfer_Orbit_Radius * (1-Eccentricity**2)
        / (1+Eccentricity*np.cos(Theta_Vec))
    );


    # rocket Cartesian coordinates
    # x = r*cos(theta + theta_E)
    # y = r*sin(theta + theta_E)

    X_Vec = Radius_Vec*np.cos(
        Theta_Vec + Earth_Angle
    );

    Y_Vec = Radius_Vec*np.sin(
        Theta_Vec + Earth_Angle
    );


    # rocket position vector

    Rocket_Position_Vec = np.column_stack(
        (X_Vec, Y_Vec)
    );


    # stationary planetary position vectors
    # planetary motion is not simulated

    Earth_Position_Vec = np.tile(
        Earth_Position, (Num_Steps, 1)
    );

    Mars_Position_Vec = np.tile(
        Mars_Position, (Num_Steps, 1)
    );


    # results

    print("Earth initial position =", Earth_Position, "m");

    print("Mars initial position =", Mars_Position, "m");

    print("Transfer semi-major axis =",
          Transfer_Orbit_Radius, "m");

    print("Transfer eccentricity =", Eccentricity);

    print("Theoretical transfer duration =",
          Transfer_Time/Seconds_Per_Day, "days");


    return (
        Theta_Vec,
        Earth_Position_Vec,
        Mars_Position_Vec,
        Rocket_Position_Vec
    )

