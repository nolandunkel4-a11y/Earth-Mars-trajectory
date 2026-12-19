import numpy as np

# planetary masses (kg)

M_Earth = 5.972 * 10**24;
M_sun = 1.989 * 10**30;
M_Mars = 6.417 * 10**23;


# planetary orbital radii (m)

R_Sun2Earth = 1.496 * 10**11;
R_Sun2Mars = 1.524 * R_Sun2Earth;


# planetary physical radii (m)

Earth_radius = 6.371 * 10**6;
Mars_radius = 3.389 * 10**6;
sun_radius = 6.957 * 10**8;


# rocket masses (kg)

M_RocketInitial = 2.97 * 10**6;
M_RocketFinal = 1.13 * 10**5;


# gravitational constant (m^3/kg*s^2)

Gravitational_C = 6.674 * 10**(-11);


# gravitational parameters
# mu = G*M

Mu_Earth = Gravitational_C * M_Earth;
Mu_Sun = Gravitational_C * M_sun;
Mu_Mars = Gravitational_C * M_Mars;


# sun initial conditions

sun_postion = np.array([0.0, 0.0]);
sun_velocity = np.array([0.0, 0.0]);
sun_acceleration = np.array([0.0, 0.0]);


# conversion factors

Seconds_Per_Day = 24 * 3600;
AU = R_Sun2Earth;

# ideal Hohmann transfer phase angle
# a = (r_E + r_M)/2
# T = pi*sqrt(a**3/Mu_Sun)
# omega_M = sqrt(Mu_Sun/r_M**3)
# phi = pi - omega_M*T

Transfer_Orbit_Radius = (R_Sun2Earth + R_Sun2Mars)/2;

Transfer_Time = np.pi * np.sqrt(
    Transfer_Orbit_Radius**3 / Mu_Sun
);

Omega_Mars = np.sqrt(Mu_Sun / R_Sun2Mars**3);

Ideal_Phase_Angle = np.rad2deg(
    np.pi - Omega_Mars*Transfer_Time
);