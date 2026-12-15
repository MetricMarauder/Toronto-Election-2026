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
    x=data[data["Race"]==race]
    x["Ward"]=x["Ward"].astype(str).str.zfill(2)
    x["SubDivision"]=x["SubDivision"].astype(str).str.zfill(3)
    x["AREA_LONG_CODE"]=x["Ward"]+x["SubDivision"]
    x["Label"]=x["WardName"] + ", Subdivision " + x["SubDivision"].astype(str)
    merged=shape.merge(x,on="AREA_LONG_CODE",how="left")
    return merged
    


def main():
    os.makedirs("maps",exist_ok=True)   
    
    data = pd.read_csv("data/results.csv")
    shape=get_shape()
    m=None
   
    for race in data["Race"].unique():
        joined=join(shape,data,race)
        joined=joined.dropna(subset=["Total"])
        if joined["Winner"].isna().all():
            print("skipped (acclaimed, no votes):", race)
            continue
        mappedfile=race.replace(", ", "_")
        print(mappedfile)
        m=joined.explore(column="Winner",tooltip=["AREA_LONG_CODE","Winner","Total"])
        path=os.path.join("maps",mappedfile+".html")
        m.save(path)

     


if __name__ == "__main__":
    main()