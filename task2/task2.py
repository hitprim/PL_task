import sys

def read_ellipse(filename):
    with open(filename) as f:
        lines = f.readlines()
        
        center = lines[0].split()
        c_x = float(center[0])
        c_y = float(center[1])
        
        radius = lines[1].split()
        r_x = float(radius[0])
        r_y = float(radius[1])

    return c_x, c_y, r_x, r_y

def read_points(filename):
    points = []
    with open(filename) as f:
        for line in f:
            point = line.split()
            x = float(point[0])
            y = float(point[1])
            points.append((x, y))
            
    return points

def check_point_position(p_x, p_y, c_x, c_y, r_x, r_y):
    result = ((p_x - c_x) / r_x) ** 2 + ((p_y - c_y) / r_y) ** 2
    
    if result == 1:
        return 0
    elif result < 1:
        return 1
    else:
        return 2

def main():
    elip_file = sys.argv[1]
    point_file = sys.argv[2]
    
    c_x, c_y, r_x, r_y = read_ellipse(elip_file)
    points = read_points(point_file)
    
    for p_x, p_y in points:
        position = check_point_position(p_x, p_y, c_x, c_y, r_x, r_y)
        print(position)

if __name__ == "__main__":
    main()
