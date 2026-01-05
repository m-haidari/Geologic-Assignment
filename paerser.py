import csv
import re
from models import ImageMetadata

def parse_number(value):
    if value is None or value == "":
        return None
    try:
        if type(value) == float:
            return float(value)
        return int(value)
    except ValueError:
        return None


def parse_boolean(value):
    if value is None:
        return None
    return value.strip().lower() == "yes"

def parse_tags(value):
    if not value:
        return []
    value = value.strip('"')
    return [val.strip() for val in value.split(',')]


#convert dcm coordinate to decimal
def dms_to_decimal(dms):
    match = re.match(r"(\d+)\s*°\s*(\d+)'\s*([NSEW])", dms)

    if not match:
        raise ValueError("Invalid dms format")
    
    degrees, minuts, direction = match.groups()
    decimal = float(degrees) +float(minuts) / 60

    if direction in ('S', 'W'):
        decimal *= -1

    return decimal
    

def parse_coordinate(value):
    if not value:
        return None
    value = value.replace('Â', '')
    lat, long = value.split(',')
    clean_lat = lat.strip()
    clean_long = long.strip()
    try:
        lat = float(clean_lat)
        long = float(clean_long)
        return lat, long
    except ValueError:
        pass

    try:
        lat = dms_to_decimal(clean_lat)
        long = dms_to_decimal(clean_long)
        return lat, long
    
    except ValueError:
        return None


def get_metadata(row: dict):
    metadata = {}

    for key, value in row.items():
        value = value.strip() if value else None

        if key in ("Image Size (MB)", "Image X", "Image Y", "DPI", "Bit color"):
            metadata[key] = parse_number(value)
        elif key == "Favorite":
            metadata[key] = parse_boolean(value)
        elif key == "(Center) Coordinate":
            metadata["Coordinate"] = parse_coordinate(value)
        elif key == "User Tags":
            metadata[key] = parse_tags(value)
        else:
            metadata[key] = value if value != "" else None
    return metadata


def load_images(filepath):
    images = []
    with open(filepath, newline="", encoding="utf-8-sig") as file:
        reader = csv.DictReader(file)
        for row in reader:
            filename = row.get("Filename")
            metadata = get_metadata(row)
            images.append(ImageMetadata(filename, metadata))

    return images



