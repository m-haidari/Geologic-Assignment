def point_in_polygon(point, polygon):
    
    x, y = point
    inside = False

    size = len(polygon)
    for i in range(size):
        x1, y1 = polygon[i]
        x2, y2 = polygon[(i+1) % size]

        if ((y < y1) != (y < y2)) and (
            x < x1 + ((y - y1) / (y2 - y1)) * (x2 - x1)
         ):
            inside = not inside

    return inside