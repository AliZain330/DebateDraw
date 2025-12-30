import random
from tabulate import tabulate
import requests

class Team:
    def __init__(self,name):
        self.name=name

class Adju:
    def __init__(self,name):
        self.name=name

def main():
    print("Welcome to the Parlimentary Debating Competition generator")
    num_teams=get_num_teams()
    gen_team_data(num_teams)
    gen_adj_data()
    for i in range(1,5):
        motion=get_random_motion()
        print(f"Round: {i}")
        print(f"Motion: {motion}")
        print(make_draws())

def get_num_teams():
    while True:
        try:
            Num_teams=int(input("Please enter the number of teams participating:"))
            if not Num_teams%2==0:
                print("Number of teams must be even")
            elif Num_teams>0:
                return Num_teams
        except ValueError:
            print("Please enter number")

def gen_team_data(n):
    global teams
    teams=[]
    for i in range(1,n+1):
        name=input(f"Enter team number {i}'s name:")
        teams.append(Team(name))

def gen_adj_data():
    global adjs
    adjs=[]
    while True:
        try:
            num=int(input("Enter number of adjudicators coming to the event:"))
            if num<len(teams)//2:
                print("Adjudicators shall be greater in number than teams/2")
            elif num>0:
                break
        except ValueError:
            print("enter a valid number")

    for i in range(1,num+1):
        name=input(f"Enter Adjudicator number {i}'s name:")
        adjs.append(Adju(name))

def make_draws():
    loc_adj=adjs[:]
    loc_teams=teams[:]
    draws=[]

    for _ in range(len(loc_teams) // 2):
        r_adjs = []
        matches = len(loc_teams) // 2
        adjs_per_match = len(loc_adj) // matches
        for _ in range(adjs_per_match):
            r_adjs.append(loc_adj.pop(random.randrange(len(loc_adj))))

        opp=loc_teams.pop(random.randrange(len(loc_teams)))
        prop=loc_teams.pop(random.randrange(len(loc_teams)))
        draws.append({"adjudicators":", ".join(adj.name for adj in r_adjs),
                      "proposition":prop.name,
                      "vs":"vs",
                      "opposition":opp.name})

    return (tabulate(draws, headers="keys", tablefmt="pipe"))

def get_random_motion():

    DATASET = "kokhayas/english-debate-motions-utds"
    BASE = "https://datasets-server.huggingface.co/rows"

    r = requests.get(BASE, params={
        "dataset": DATASET,
        "config": "default",
        "split": "train",
        "offset": 0,
        "length": 1
    })
    r.raise_for_status()
    total = r.json()["num_rows_total"]

    offset = random.randrange(total)
    r = requests.get(BASE, params={
        "dataset": DATASET,
        "config": "default",
        "split": "train",
        "offset": offset,
        "length": 1
    })
    r.raise_for_status()
    return r.json()["rows"][0]["row"]["motion"]

if __name__=="__main__":
    main()



