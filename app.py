from join import get_shape, join
import streamlit as st
import pandas as pd
from streamlit_folium import st_folium

def app(data,shape,candidates,races):
    st.title("Toronto Election Map")
    race=st.selectbox("Race",races)
    view=st.radio('Color by',["Winner","Closeness"],horizontal=True)
    joined=join(shape,data,race)
    joined=joined.dropna(subset=["Total"])

    if joined["Winner"].isna().all():
        st.info(f"{race}: acclaimed, no votes")
        st.stop()
    few_winners = joined["Winner"].nunique() <= 10      # Councillor has 69: a legend that long covers the map
    if view=='Winner':
        m=joined.explore(column='Winner',tooltip=["Label","Winner","Total","Margin"],tiles="CartoDB positron",legend=few_winners)
    else:
        m=joined.explore(column='Margin',tooltip=["Label","Winner","Total","Margin"],tiles="CartoDB positron",cmap="Reds_r",vmin=0,vmax=50,legend=True)
    out=st_folium(m,use_container_width=True,returned_objects=['last_active_drawing'],height=700)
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
        st.bar_chart(box,x='Candidate',y="Votes",sort="-Votes",horizontal=True)


@st.cache_data
def load():
    # Streamlit reruns this whole file on every click. @st.cache_data loads the files once and reuses them.
    data = pd.read_csv("data/results.csv")
    candidates = pd.read_csv("data/all_offices_consolidation.csv")
    shape=get_shape()
    return data, shape, candidates


def main():
    data, shape, candidates = load()
    list_of_races=data["Race"].unique()
    app(data,shape,candidates,list_of_races)

if __name__ == "__main__":
    main()
