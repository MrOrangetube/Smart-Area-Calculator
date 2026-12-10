import math

def triangleSAS(a: float, b: float, angle_C: float) -> float:
    if a <= 0 or b <= 0 or not (0 < angle_C < 180):
        return 0.0
    return 0.5 * a * b * math.sin(math.radians(angle_C))

def triangleSSS(a: float, b: float, c: float) -> float:
    if a <= 0 or b <= 0 or c <= 0:
        return 0.0
    if a + b <= c or a + c <= b or b + c <= a:
        return 0.0
    s = (a + b + c) / 2
    return math.sqrt(s * (s - a) * (s - b) * (s - c))

def triangleASA(angle_A: float, angle_B: float, side_c: float) -> float:
    if side_c <= 0 or angle_A <= 0 or angle_B <= 0 or angle_A + angle_B >= 180:
        return 0.0
    angle_C = 180 - angle_A - angle_B
    sinA = math.sin(math.radians(angle_A))
    sinB = math.sin(math.radians(angle_B))
    sinC = math.sin(math.radians(angle_C))
    return (side_c ** 2) * sinA * sinB / (2 * sinC)


def triangleAAS(angle_A: float, angle_B: float, side_a: float) -> float:
    if side_a <= 0 or angle_A <= 0 or angle_B <= 0 or angle_A + angle_B >= 180:
        return 0.0
    angle_C = 180 - angle_A - angle_B
    sinA = math.sin(math.radians(angle_A))
    sinB = math.sin(math.radians(angle_B))
    sinC = math.sin(math.radians(angle_C))

    return (side_a ** 2) * sinB * sinC / (2 * sinA)
