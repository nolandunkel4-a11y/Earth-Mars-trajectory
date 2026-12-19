import numpy as np
import matplotlib.pyplot as plt
from Variables import *


def Plot_Trajectory(Earth_Position_Vec,
                    Mars_Position_Vec,
                    Rocket_Position_Vec):

    theta = np.linspace(0, 2*np.pi, 1000);


    # circular orbit equations
    # x = r*cos(theta)
    # y = r*sin(theta)

    Earth_Orbit_X = R_Sun2Earth*np.cos(theta)/AU;
    Earth_Orbit_Y = R_Sun2Earth*np.sin(theta)/AU;

    Mars_Orbit_X = R_Sun2Mars*np.cos(theta)/AU;
    Mars_Orbit_Y = R_Sun2Mars*np.sin(theta)/AU;


    plt.figure(figsize=(10, 10));


    # planetary orbits

    plt.plot(
        Earth_Orbit_X, Earth_Orbit_Y,
        linestyle="--", label="Earth orbit"
    );

    plt.plot(
        Mars_Orbit_X, Mars_Orbit_Y,
        linestyle="--", label="Mars orbit"
    );


    # rocket trajectory

    plt.plot(
        Rocket_Position_Vec[:, 0]/AU,
        Rocket_Position_Vec[:, 1]/AU,
        label="Rocket trajectory"
    );


    # sun position

    plt.scatter(0, 0, s=150, label="Sun");


    # initial Earth position

    plt.scatter(
        Earth_Position_Vec[0, 0]/AU,
        Earth_Position_Vec[0, 1]/AU,
        label="Earth initial"
    );


    # initial Mars position

    plt.scatter(
        Mars_Position_Vec[0, 0]/AU,
        Mars_Position_Vec[0, 1]/AU,
        label="Mars initial"
    );


    # final Mars position

    plt.scatter(
        Mars_Position_Vec[-1, 0]/AU,
        Mars_Position_Vec[-1, 1]/AU,
        label="Mars final"
    );


    # final rocket position

    plt.scatter(
        Rocket_Position_Vec[-1, 0]/AU,
        Rocket_Position_Vec[-1, 1]/AU,
        marker="x",
        label="Rocket final"
    );


    plt.xlabel("X Position (AU)");
    plt.ylabel("Y Position (AU)");
    plt.title("Earth to Mars Orbital Transfer");

    plt.axis("equal");
    plt.grid();
    plt.legend();
    plt.show();
