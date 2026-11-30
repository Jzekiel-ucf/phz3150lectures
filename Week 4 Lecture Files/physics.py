import numpy as np

def c_mass(masses,coord, printout = 0):
    """Calculates the center of mass of a system of N masses.
    Input: Masses (1-N array of masses)
            Coord (3xN array of position vectors to each mass
    Output: Position vector of system's center of mass"""
    
    m_total = np.sum(masses)
    cm = np.sum(masses*coord,1)/m_total
    

    if printout == 1:
        print(f"center of mass is at {cm} m from the origin.")

    
    return cm