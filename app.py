import argparse
from paerser import load_images
from search import make_result, build_polygon, search


def parse_polygon(value):
    points = []
    for pair in value.split(";"):
        lat, lon = pair.split(",")
        points.append((float(lat), float(lon)))
    return points


def main():
    parser = argparse.ArgumentParser(description=" Image Metadata Search")
    parser.add_argument("--csv", required=True, help="Path to CSV file")
    parser.add_argument("--filter", action="append", help="Filter expression (DPI>180)")
    parser.add_argument("--polygon", help="Polygon Searc lat,long;lat,long;lat,long")

    args = parser.parse_args()

    #images = load_images("image_library.csv")
    images = load_images(args.csv)
    search_items = []
   
    if args.filter:
        for f in args.filter:
            search_items.append(make_result(f))
    
    if args.polygon:
        polygon = parse_polygon(args.polygon)
        search_items.append(build_polygon(polygon))

    

    results = search(images, search_items)
    for img in results:
        print(img.filename)


if __name__=="__main__":
    main()