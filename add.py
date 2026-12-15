import pandas as pd

def summarize(data):
    total=data.groupby(['Race', 'Ward', 'SubDivision','WardName'])['Votes'].sum()
    winner=data.sort_values(by="Votes",ascending=False).groupby(['Race','Ward','SubDivision','WardName'])['Candidate'].first()

    data["Top"]=data.groupby(['Race','Ward','SubDivision','WardName'])["Votes"].transform("max")
    leaders=data[data["Votes"]==data['Top']]
    count=leaders.groupby(['Race','Ward','SubDivision','WardName']).size()


    results=pd.DataFrame({"Total": total,"Winner":winner, "Count":count}).reset_index()
    results.loc[results["Count"]>1,"Winner"]="Tie"
    results.loc[results["Total"]==0,"Winner"]=None

    return results


def main():
    data = pd.read_csv('data/all_offices_consolidation.csv')
    results=summarize(data)
    print(results)
    results.to_csv("data/results.csv",index=False)



if __name__ == "__main__":
    main()