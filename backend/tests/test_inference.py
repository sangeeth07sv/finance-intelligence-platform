from app.inference import scenario

def test_scenario():
    assert scenario(12000,8000,-15)["scenario"]==2200
