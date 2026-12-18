from src.video import Video, PLVideo


def test_video_creation():
    video1 = Video('AWX4JnAnjBE')
    assert str(video1) == 'GIL в Python: зачем он нужен и как с этим жить'
    assert video1.video_id == 'AWX4JnAnjBE'
    assert video1.view_count == 120000
    assert video1.like_count == 5000


def test_video_unknown_id():
    video = Video('unknown-id')
    assert video.title is None
    assert video.like_count is None
    assert str(video) == ''


def test_plvideo_creation():
    video2 = PLVideo('4fObz_qw9u4', 'PLv_zOGKKxVph_8g2Mqc3LMhj0M_BfasbC')
    assert str(video2) == 'MoscowPython Meetup 78 - вступление'
    assert video2.playlist_id == 'PLv_zOGKKxVph_8g2Mqc3LMhj0M_BfasbC'
    assert video2.video_id == '4fObz_qw9u4'


def test_plvideo_inherits_video():
    video2 = PLVideo('4fObz_qw9u4', 'PLv_zOGKKxVph_8g2Mqc3LMhj0M_BfasbC')
    assert video2.view_count == 50000
    assert isinstance(video2, Video)


def test_video_broken_id():
    broken_video = Video('broken_video_id')
    assert broken_video.title is None
    assert broken_video.like_count is None
    assert broken_video.view_count is None
    assert broken_video.url is None
