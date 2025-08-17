import numpy as np
import math

def dh_matrix(theta, a, alpha, d):
    """Create a Denavit-Hartenberg transformation matrix."""
    cos_theta = math.cos(theta)
    sin_theta = math.sin(theta)
    cos_alpha = math.cos(alpha)
    sin_alpha = math.sin(alpha)
    
    return np.array([
        [cos_theta, -sin_theta * cos_alpha,  sin_theta * sin_alpha, a * cos_theta],
        [sin_theta,  cos_theta * cos_alpha, -cos_theta * sin_alpha, a * sin_theta],
        [0,          sin_alpha,             cos_alpha,             d],
        [0,          0,                      0,                     1]
    ])

def forward_kinematics(joint_angles, link_lengths=None):
    """
    Calculate the end-effector position for a 4-DOF robot arm.
    
    :param joint_angles: List of joint angles [j1, j2, j3, j4] in radians
    :param link_lengths: List of link lengths [L1, L2, L3, L4] in meters
    :return: 3D coordinates of the end-effector [x, y, z]
    """
    if link_lengths is None:
        link_lengths = [1.0, 1.0, 1.0, 1.0]  # Default to 1m per link
        
    # Unpack joint angles
    j1, j2, j3, j4 = joint_angles
    
    # Unpack link lengths
    L1, L2, L3, L4 = link_lengths
    
    # Define DH parameters (theta, a, alpha, d)
    # Note: alpha angles are ±π/2 to ensure perpendicular joint axes
    dh_params = [
        (j1,    0,   math.pi/2,  0),    # Joint 1
        (j2,   L2,   0,          0),    # Joint 2
        (j3,   L3,   0,          0),    # Joint 3
        (j4,   L4,   0,          0)     # Joint 4
    ]
    
    # Start with identity matrix
    T = np.identity(4)
    
    # Multiply transformation matrices
    for params in dh_params:
        T = T @ dh_matrix(*params)
    
    # Extract position from final transformation matrix
    position = T[:3, 3]
    return position

# Test cases
if __name__ == "__main__":
    # Test 1: All zero angles (straight configuration)
    test1 = forward_kinematics([0, 0, 0, 0])
    print(f"Test 1 (0°,0°,0°,0°):\nEnd-effector position = {test1}\n")
    
    # Test 2: 90° at first joint
    test2 = forward_kinematics([math.pi/2, 0, 0, 0])
    print(f"Test 2 (90°,0°,0°,0°):\nEnd-effector position = {test2}\n")
    
    # Test 3: 90° at second joint
    test3 = forward_kinematics([0, math.pi/2, 0, 0])
    print(f"Test 3 (0°,90°,0°,0°):\nEnd-effector position = {test3}\n")
    
    # Test 4: 45° at all joints
    test4 = forward_kinematics([math.pi/4, math.pi/4, math.pi/4, math.pi/4])
    print(f"Test 4 (45°,45°,45°,45°):\nEnd-effector position = {test4}")