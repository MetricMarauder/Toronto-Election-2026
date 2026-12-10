import geopandas as gpd
import pandas as pd , os

def get_shape():
    URL="https://gis.toronto.ca/arcgis/rest/services/cot_geospatial6/FeatureServer/10/query?where=1%3D1&outFields=*&f=geojson&resultOffset=0&resultRecordCount=2000"
    if not os.path.exists("data/subdivisions.gpkg"):
        shape=gpd.read_file(URL)
        shape.to_file("data/subdivisions.gpkg")
    else:
        shape=gpd.read_file("data/subdivisions.gpkg")
    return shape
    
def join(shape,data,race):
    data[data["Race"].str()==race]
    
    


def main():
    data = pd.read_csv("data/results.csv")
    shape=get_shape()
    m=None
   
    for race in data["Race"].unique():
        joined=join(shape,data,race)
        mappedfile=race.replace(", ", "_")
        



if __name__ == "__main__":
    main()