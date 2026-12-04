import pandas as pd


def load_file(file):
    tabs = pd.read_excel(file, header=1, sheet_name=None)
    pieces = []
    for name, tab in tabs.items():
        tab = tab.rename(columns={"Subdivision": "Candidate"})
        tab = tab.drop(columns="Total")

        tab = tab.melt(id_vars="Candidate", var_name="SubDivision", value_name="Votes")
        tab["Ward"] = int(name.split()[-1])         # "Ward 1" -> ["Ward", "1"] -> 1
        pieces.append(tab)

    everything = pd.concat(pieces, ignore_index=True)
    everything["SubDivision"] = everything["SubDivision"].astype(int)
    everything["Votes"] = everything["Votes"].astype(int)
    assert everything["Votes"].sum() == 982_660, "total doesn't match the city's"
    return everything


def main():
    data = load_file("data/Poll_By_Poll_All_Offices.xlsx")
    print(data)


if __name__ == "__main__":
    main()