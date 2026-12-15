from join import get_shape, join
import streamlit as st
import pandas as pd
from streamlit_folium import st_folium 

def app(data,shape,races):
    st.title("Toronto Election Map")
    race=st.selectbox("Race",races)
    joined=join(shape,data,race)
    joined=joined.dropna(subset=["Total"])
    
    if joined["Winner"].isna().all():
        st.info(f"{race}skipped (acclaimed, no votes):")
        st.stop()
    m=joined.explore(column='Winner',tooltip=["Label","Winner","Total"],tiles="CartoDB positron")
    st_folium(m,use_container_width=True,returned_objects=[],height=700,z=11)




def main():
    data = pd.read_csv("data/results.csv")
    shape=get_shape()
    list_of_races=data["Race"].unique()
    app(data,shape,list_of_races)

if __name__ == "__main__":
    main()