# Image Metadata Search

## Overview
This application loads imgae metadata from a csv file and allows users to filter images based on metdata properties and geographical points.

## Description 
For this project, I focused on keeping the design simple and easy to follow while meeting all of the requirements. I used a layered approach to separate data loading, data representation, searching, and geospatial logic. This helped keep each part of the code focused on a single responsibility and made the overall system easier to reason about and extend.
Image metadata is loaded from a CSV file and normalized so that different image types and optional fields can be handled consistently. Searches are implemented by converting each search condition into a small filter function and applying all filters using logical AND operations. For location-based searches, I used the Ray-casting algorithm to determine whether an image’s coordinate falls inside a user-defined polygon, since it is reliable and can be implemented using only standard Python libraries.

# Requirments
- Python 3.x
- Python libraries (csv, argparse)

## How to run and use
```bash
py app.py --csv "image_library.csv"
py app.py --csv "image_library.csv" --filter "DPI>200"
py app.py --csv "image_library.csv" --filter "DPI>200" --filter "Favorite=true"
py app.py --csv "image_library.csv" --polygon "51.20,-114.30;50.90,-114.40;51.00,-113.80"
```

## Future Improvment
If this were a commercial project, I would focus on improving performance and scalability by adding indexing for commonly searched fields and more efficient handling of geospatial queries. I would also add stronger validation, automated tests, and a persistent storage layer instead of relying entirely on in-memory data.