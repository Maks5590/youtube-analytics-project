from src.channel import Channel


def test_channel_creation():
    channel = Channel('UC-OVMPlMA3-YCIeg4z5z23A')
    assert channel.channel_id == 'UC-OVMPlMA3-YCIeg4z5z23A'
    assert channel.title == "MoscowPython"
    assert channel.subscriber_count == 25900


def test_channel_print_info(capsys):
    channel = Channel('UC-OVMPlMA3-YCIeg4z5z23A')
    channel.print_info()
    captured = capsys.readouterr()
    assert "MoscowPython" in captured.out
    assert "25900" in captured.out


def test_channel_attributes():
    channel = Channel('test-id')
    assert channel.view_count == 2303120
    assert channel.video_count == 685
    assert channel.country == "RU"
