import json
import os

import pytest

from src.channel import Channel, MockService


def test_channel_creation():
    channel = Channel('UC-OVMPlMA3-YCIeg4z5z23A')
    assert channel.channel_id == 'UC-OVMPlMA3-YCIeg4z5z23A'
    assert channel.title == 'MoscowPython'
    assert channel.subscriber_count == 25900


def test_channel_id_read_only():
    channel = Channel('test-id')
    with pytest.raises(AttributeError):
        channel.channel_id = 'Новое название'


def test_channel_url():
    channel = Channel('UC-OVMPlMA3-YCIeg4z5z23A')
    assert channel.url == 'https://www.youtube.com/channel/UC-OVMPlMA3-YCIeg4z5z23A'


def test_get_service():
    service = Channel.get_service()
    assert isinstance(service, MockService)


def test_print_info(capsys):
    channel = Channel('UC-OVMPlMA3-YCIeg4z5z23A')
    channel.print_info()
    captured = capsys.readouterr()
    assert 'MoscowPython' in captured.out
    assert '25900' in captured.out


def test_to_json():
    filename = 'test_channel.json'
    channel = Channel('UC-OVMPlMA3-YCIeg4z5z23A')
    channel.to_json(filename)
    assert os.path.exists(filename)
    with open(filename, 'r', encoding='utf-8') as file:
        data = json.load(file)
    assert data['channel_id'] == 'UC-OVMPlMA3-YCIeg4z5z23A'
    assert data['title'] == 'MoscowPython'
    os.remove(filename)


def test_str():
    channel = Channel('UC-OVMPlMA3-YCIeg4z5z23A')
    assert str(channel) == 'MoscowPython (https://www.youtube.com/channel/UC-OVMPlMA3-YCIeg4z5z23A)'


def test_add():
    ch1 = Channel('UC-OVMPlMA3-YCIeg4z5z23A')
    ch2 = Channel('UCwHL6WHUarjGfUM_586me8w')
    assert ch1 + ch2 == 100100


def test_sub():
    ch1 = Channel('UC-OVMPlMA3-YCIeg4z5z23A')
    ch2 = Channel('UCwHL6WHUarjGfUM_586me8w')
    assert ch1 - ch2 == -48300
    assert ch2 - ch1 == 48300


def test_comparison():
    ch1 = Channel('UC-OVMPlMA3-YCIeg4z5z23A')
    ch2 = Channel('UCwHL6WHUarjGfUM_586me8w')
    assert not ch1 > ch2
    assert not ch1 >= ch2
    assert ch1 < ch2
    assert ch1 <= ch2
    assert not ch1 == ch2
