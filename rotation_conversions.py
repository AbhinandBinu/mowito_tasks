import numpy as np
import math

def euler_to_quaternion(roll, pitch, yaw):
    """
    Convert Euler angles (in radians) to quaternion.
    Handles gimbal lock cases where pitch = ±π/2.
    
    :param roll: Rotation around x-axis (radians)
    :param pitch: Rotation around y-axis (radians)
    :param yaw: Rotation around z-axis (radians)
    :return: Quaternion as [w, x, y, z]
    """
    # Handle gimbal lock (pitch = ±π/2)
    gimbal_lock = False
    if abs(abs(pitch) - math.pi/2) < 1e-7:
        gimbal_lock = True
        # Arbitrary solution: set yaw to 0 and combine rotations
        yaw = 0
        roll = roll + math.copysign(yaw, pitch)

    # Compute half angles
    cy = math.cos(yaw * 0.5)
    sy = math.sin(yaw * 0.5)
    cp = math.cos(pitch * 0.5)
    sp = math.sin(pitch * 0.5)
    cr = math.cos(roll * 0.5)
    sr = math.sin(roll * 0.5)

    # Compute quaternion components
    w = cr * cp * cy + sr * sp * sy
    x = sr * cp * cy - cr * sp * sy
    y = cr * sp * cy + sr * cp * sy
    z = cr * cp * sy - sr * sp * cy

    # Normalize quaternion
    norm = math.sqrt(w*w + x*x + y*y + z*z)
    if norm < 1e-7:
        return [1.0, 0.0, 0.0, 0.0]  # Identity quaternion for undefined rotation
    
    return [w/norm, x/norm, y/norm, z/norm]

def quaternion_to_euler(q):
    """
    Convert quaternion to Euler angles (in radians).
    Handles edge cases and gimbal lock.
    
    :param q: Quaternion as [w, x, y, z]
    :return: Euler angles as (roll, pitch, yaw) in radians
    """
    w, x, y, z = q
    
    # Normalize quaternion
    norm = math.sqrt(w*w + x*x + y*y + z*z)
    if norm < 1e-7:
        return (0.0, 0.0, 0.0)  # Return zeros for undefined rotation
    
    w, x, y, z = w/norm, x/norm, y/norm, z/norm
    
    # Roll (x-axis rotation)
    sinr_cosp = 2 * (w*x + y*z)
    cosr_cosp = 1 - 2*(x*x + y*y)
    roll = math.atan2(sinr_cosp, cosr_cosp)
    
    # Pitch (y-axis rotation)
    sinp = 2 * (w*y - z*x)
    if abs(sinp) >= 1:
        # Use 90° if out of range (gimbal lock)
        pitch = math.copysign(math.pi / 2, sinp)
    else:
        pitch = math.asin(sinp)
    
    # Yaw (z-axis rotation)
    siny_cosp = 2 * (w*z + x*y)
    cosy_cosp = 1 - 2*(y*y + z*z)
    yaw = math.atan2(siny_cosp, cosy_cosp)
    
    return (roll, pitch, yaw)

def main():
    # Test cases including edge cases
    test_cases = [
        (0, 0, 0),                    # Zero rotation
        (math.pi/2, 0, 0),             # 90° roll
        (0, math.pi/2, 0),             # 90° pitch (gimbal lock)
        (0, -math.pi/2, 0),            # -90° pitch (gimbal lock)
        (math.pi/4, math.pi/3, math.pi/2),  # Arbitrary rotation
        (0, 0, math.pi),               # 180° yaw
        (math.pi, math.pi, math.pi)    # All 180°
    ]
    
    print("Euler to Quaternion then back to Euler:")
    print("{:<30} | {:<30} | {:<30}".format(
        "Original Euler (rad)", "Quaternion", "Converted Back Euler (rad)"))
    print("-" * 95)
    
    for r, p, y in test_cases:
        # Convert to quaternion
        q = euler_to_quaternion(r, p, y)
        
        # Convert back to Euler
        r_back, p_back, y_back = quaternion_to_euler(q)
        
        print("({:7.4f}, {:7.4f}, {:7.4f}) | [{:6.4f}, {:6.4f}, {:6.4f}, {:6.4f}] | ({:7.4f}, {:7.4f}, {:7.4f})".format(
            r, p, y, q[0], q[1], q[2], q[3], r_back, p_back, y_back))

if __name__ == "__main__":
    main()