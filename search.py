from geo import point_in_polygon


def make_result(expression: str):
    if ">" in expression:
        field, value = expression.split(">")
        try:
            value = float(value.strip())
            return lambda img: img.metadata.get(field) is not None and img.metadata.get(field) > value
        except Exception as e:
            print(f"Error: {e}")

    if "<" in expression:
        field, value = expression.split("<")
        try:
            value = float(value.strip())
            return lambda img: img.metadata.get(field) is not None and img.metadata.get(field) < value
    
        except Exception as e:
            print(f"Error: {e}")

    if "=" in expression:
        field, value = expression.split("=")
        value = value.strip().lower()
        return lambda img: str(img.metadata.get(field)).lower() == value
        
    raise ValueError(f"Invalid filter expression")



def build_polygon(polygon):
    def predict(img):
        coord = img.metadata.get("Coordinate")
        if coord is None:
            return False
        return point_in_polygon(coord, polygon)
    
    return predict


def search(images, search_items):
    results = images
    for item in search_items:
        results = filter(item, results)

    return list(results)

