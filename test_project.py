from project import get_quests, player, player_stats, gen_quest

def test_get_quests():
    assert len(get_quests()["quests"]) == 200

def test_player():
    assert "name" in player()
    assert "xp" in player()
    assert "streak" in player()
    assert "quests_completed" in player()
    assert "total_quests" in player()
    assert "questrn" in player()
    assert "ajbhcjhbzcnd" not in player()

def test_player_stats():
    assert isinstance(player_stats(), str)
    assert "Your xp is" in player_stats()
    assert "Your streak is" in player_stats()
    assert "You have completed" in player_stats()
    assert "You have claimed" in player_stats()
    assert "aubjfhsdsbjh" not in player_stats()

def test_gen_quest():
    assert "id" in gen_quest()
    assert "title" in gen_quest()
    assert "description" in gen_quest()
    assert "xp" in gen_quest()
    assert "difficulty" in gen_quest()
    assert "cahisdbfcdj" not in gen_quest()