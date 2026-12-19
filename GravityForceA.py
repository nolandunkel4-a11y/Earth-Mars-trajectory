import numpy as np
from Variables import *


# gravitational force magnitude
# F_g = G*m1*m2/r**2

def F_g(m_1, m_2, r):

    Force = Gravitational_C * m_1 * m_2 / r**2;

    return Force


# gravitational acceleration vector
# r_vec = r_body - r_object
# a_g = G*M*r_vec / |r_vec|**3

def A_g(M, Body_Position, Object_Position):

    r_vec = Body_Position - Object_Position;

    r = np.linalg.norm(r_vec);

    Acceleration = Gravitational_C * M * r_vec / r**3;

    return Acceleration


# gravitational potential energy
# U_g = -G*M*m/r

def U_g(M, m, r):

    Potential_Energy = -Gravitational_C * M * m / r;

    return Potential_Energy


# circular orbital velocity
# v = sqrt(G*M/r)

def V_Orbit(M, r):

    Velocity = np.sqrt(Gravitational_C * M / r);

    return Velocity


# escape velocity
# v_escape = sqrt(2*G*M/r)

def V_Escape(M, r):

    Velocity = np.sqrt(2 * Gravitational_C * M / r);

    return Velocity


# circular orbital position
# theta = theta_0 + omega*t
# r_vec = r*[cos(theta), sin(theta)]

def Orbit_Position(r, theta_0, omega, t):

    theta = theta_0 + omega*t;

    Position = r * np.array([
        np.cos(theta),
        np.sin(theta)
    ]);

    return Position


# circular orbital velocity vector
# v_vec = v*[-sin(theta), cos(theta)]

def Orbit_Velocity(v, theta):

    Velocity = v * np.array([
        -np.sin(theta),
        np.cos(theta)
    ]);

    return Velocity
