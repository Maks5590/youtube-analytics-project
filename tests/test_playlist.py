import datetime

from src.playlist import PlayList


def test_playlist_creation():
    pl = PlayList('PLv_zOGKKxVpj-n2qLkEM2Hj96LO6uqgQw')
    assert pl.title == "Moscow Python Meetup №81"
    assert pl.url == "https://www.youtube.com/playlist?list=PLv_zOGKKxVpj-n2qLkEM2Hj96LO6uqgQw"


def test_total_duration():
    pl = PlayList('PLv_zOGKKxVpj-n2qLkEM2Hj96LO6uqgQw')
    duration = pl.total_duration
    assert isinstance(duration, datetime.timedelta)
    assert duration.total_seconds() == 6592.0
    assert str(duration) == "1:49:52"


def test_show_best_video():
    pl = PlayList('PLv_zOGKKxVpj-n2qLkEM2Hj96LO6uqgQw')
    assert pl.show_best_video() == "https://youtu.be/cUGyMzWQcGM"


def test_playlist_unknown_id():
    pl = PlayList('unknown-id')
    assert pl.title == 'Unknown'
    assert pl.total_duration.total_seconds() == 0
    assert pl.show_best_video() is None
