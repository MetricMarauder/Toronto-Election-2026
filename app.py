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
        st.info(f"{race} skipped (acclaimed, no votes):")
        st.stop()
    m=joined.explore(column='Winner',tooltip=["Label","Winner","Total"],tiles="CartoDB positron")
    out=st_folium(m,use_container_width=True,returned_objects=['last_active_drawing'],height=700)
    candidates=pd.read_csv('data/all_offices_consolidation.csv')
    if out and out['last_active_drawing']:
        props=out['last_active_drawing']["properties"]
        ward=int(props["Ward"])
        sub=int(props['SubDivision'])

        box=candidates[candidates["Race"]==race]
        box = box[box["Ward"] == ward]
        box = box[box["SubDivision"] == sub]
        box=box.sort_values("Votes",ascending=False)

        st.subheader(props["Label"])
        st.dataframe(box[["Candidate","Votes"]],hide_index=True)
        st.bar_chart(box,x='Candidate',y="Votes")
                               




def main():
    data = pd.read_csv("data/results.csv")
    shape=get_shape()
    list_of_races=data["Race"].unique()
    app(data,shape,list_of_races)

if __name__ == "__main__":
    main()