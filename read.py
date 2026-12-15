import pandas as pd

def ward_names(file):
    x=pd.read_excel(file,sheet_name=None, header=None, nrows=1)
    wards={}
    for name,ward in x.items():
            
        title=ward.iat[0,0].split(" ",3)[-1]
        wards[int(name.split()[-1])]=title
    return wards

def load_file(file):
    tabs = pd.read_excel(file, header=1, sheet_name=None)
    names=ward_names(file)
    pieces = []

    for name, tab in tabs.items():
        tab = tab.rename(columns={"Subdivision": "Candidate"})
        tab = tab.drop(columns="Total")
        tab = tab.dropna(subset=["Candidate"])

        tab = tab[~tab["Candidate"].str.startswith("City Ward")]
               # 3. Race: a row with no votes is a race title ("Mayor", "Councillor", ...)
        #    Copy each title down onto the candidates below it, then remove the title rows
        is_title = tab.drop(columns="Candidate").isna().all(axis=1)
        tab["Race"] = tab["Candidate"].where(is_title).ffill().str.strip()
        tab = tab[~is_title]

        tab = tab.melt(id_vars=["Candidate","Race"] ,var_name="SubDivision", value_name="Votes")
        tab["Ward"] = int(name.split()[-1])         # "Ward 1" -> ["Ward", "1"] -> 1
        pieces.append(tab)

    everything = pd.concat(pieces, ignore_index=True)
    everything["SubDivision"] = everything["SubDivision"].astype(int)
    everything["Votes"] = everything["Votes"].astype(int)
    everything["WardName"]=everything["Ward"].map(names)
    assert everything["Votes"].sum() == 2_709_526, "total doesn't match the city's"
    return everything


def main():
    data = load_file("data/Poll_By_Poll_All_Offices.xlsx")
    print(data)
    data.to_csv("data/all_offices_consolidation.csv",index=False)


if __name__ == "__main__":
    main()