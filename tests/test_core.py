from zongyuan_chronicle.core import chronicle, timeline, annal


def test_chronicle_and_timeline():
    chronicle("甲事", "详", at=100)
    chronicle("乙事", "详", at=200)
    hits = timeline(since=150)
    assert [h["title"] for h in hits] == ["乙事"]


def test_annal():
    chronicle("首", "d", at=1)
    chronicle("末", "d", at=2)
    a = annal()
    assert a["total"] >= 2 and a["first"] and a["last"]
