import pandas as pd

def summarize(data):
    total=data.groupby(['Race', 'Ward', 'SubDivision','WardName'])['Votes'].sum()
    sorted_data = data.sort_values(by="Votes", ascending=False)
    winner=sorted_data.groupby(['Race','Ward','SubDivision','WardName'])['Candidate'].first()
    
    first=sorted_data.groupby(['Race','Ward','SubDivision','WardName']).nth(0).set_index(['Race','Ward','SubDivision','WardName'])["Votes"]
    second=sorted_data.groupby(['Race','Ward','SubDivision','WardName']).nth(1).set_index(['Race','Ward','SubDivision','WardName'])["Votes"]

    data["Top"]=data.groupby(['Race','Ward','SubDivision','WardName'])["Votes"].transform("max")
    leaders=data[data["Votes"]==data['Top']]
    count=leaders.groupby(['Race','Ward','SubDivision','WardName']).size()


    results=pd.DataFrame({"Total": total,"Winner":winner, "Count":count,"First":first,"Second":second}).reset_index()
    results["Second"] = results["Second"].fillna(0).astype(int)
    results['Margin']=((results['First']-results['Second'])/results['Total']*100).round(1)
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