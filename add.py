import pandas as pd

def summarize(data):
    total=data.groupby(['Race', 'Ward', 'SubDivision'])['Votes'].sum()
    winner=data.sort_values(by="Votes",ascending=False).groupby(['Race','Ward','SubDivision'])['Candidate'].first()
    print(winner.head())
    results=pd.DataFrame({"Total": total,"Winner":winner})
    return results


def main():
    data = pd.read_csv('data/all_offices_consolidation.csv')
    results=summarize(data)
    print(results)


if __name__ == "__main__":
    main()