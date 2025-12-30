def test_make_draws():
    project = __import__("project")

    project.teams = [
        project.Team("Team1"),
        project.Team("Team2"),
        project.Team("Team3"),
        project.Team("Team4"),
    ]
    project.adjs = [
        project.Adju("A1"),
        project.Adju("A2"),
    ]

    table = project.make_draws()
    assert isinstance(table, str)
    assert "Team1" in table or "Team2" in table or "Team3" in table or "Team4" in table
    assert "A1" in table or "A2" in table

def test_team_stores_name():
    project = __import__("project")
    t = project.Team("Alpha")
    assert t.name == "Alpha"


def test_adju_stores_name():
    project = __import__("project")
    a = project.Adju("Judge1")
    assert a.name == "Judge1"
