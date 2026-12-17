import json


class MockService:
    """Заглушка объекта YouTube API."""

    def __init__(self) -> None:
        self._api_name = 'youtube'
        self._version = 'v3'

    def __repr__(self) -> str:
        return f'<MockService object for {self._api_name}:{self._version}>'


class Channel:
    """Класс для ютуб-канала"""

    _DATA = {
        'UC-OVMPlMA3-YCIeg4z5z23A': {
            'title': 'MoscowPython',
            'description': 'Видеозаписи со встреч питонистов в Москве.',
            'subscriber_count': 25900,
            'video_count': 685,
            'view_count': 2303120,
        },
        'UCwHL6WHUarjGfUM_586me8w': {
            'title': 'Highload',
            'description': 'Доклады с конференции Highload.',
            'subscriber_count': 74200,
            'video_count': 200,
            'view_count': 5000000,
        },
    }

    def __init__(self, channel_id: str) -> None:
        """Экземпляр инициализируется id канала."""
        data = self._DATA.get(channel_id, {})
        self.__channel_id = channel_id
        self.__title = data.get('title', 'Unknown')
        self.__description = data.get('description', '')
        self.__url = 'https://www.youtube.com/channel/' + channel_id
        self.__subscriber_count = data.get('subscriber_count', 0)
        self.__video_count = data.get('video_count', 0)
        self.__view_count = data.get('view_count', 0)

    @property
    def channel_id(self) -> str:
        """Read-only: id канала."""
        return self.__channel_id

    @property
    def title(self) -> str:
        """Read-only: название канала."""
        return self.__title

    @property
    def description(self) -> str:
        """Read-only: описание канала."""
        return self.__description

    @property
    def url(self) -> str:
        """Read-only: ссылка на канал."""
        return self.__url

    @property
    def subscriber_count(self) -> int:
        """Read-only: количество подписчиков."""
        return self.__subscriber_count

    @property
    def video_count(self) -> int:
        """Read-only: количество видео."""
        return self.__video_count

    @property
    def view_count(self) -> int:
        """Read-only: количество просмотров."""
        return self.__view_count

    @classmethod
    def get_service(cls) -> MockService:
        """Возвращает объект для работы с YouTube API."""
        return MockService()

    def print_info(self) -> None:
        """Выводит в консоль информацию о канале."""
        print(f'Канал: {self.__title}')
        print(f'ID: {self.__channel_id}')
        print(f'URL: {self.__url}')
        print(f'Подписчики: {self.__subscriber_count}')
        print(f'Видео: {self.__video_count}')

    def to_json(self, filename: str) -> None:
        """Сохраняет атрибуты экземпляра в JSON-файл."""
        data = {
            'channel_id': self.__channel_id,
            'title': self.__title,
            'description': self.__description,
            'url': self.__url,
            'subscriber_count': self.__subscriber_count,
            'video_count': self.__video_count,
            'view_count': self.__view_count,
        }
        with open(filename, 'w', encoding='utf-8') as file:
            json.dump(data, file, ensure_ascii=False, indent=4)

    def __str__(self) -> str:
        """Неформальное представление: <название> (<ссылка>)."""
        return f'{self.__title} ({self.__url})'

    def __add__(self, other):
        """Сложение по подписчикам."""
        return self.__subscriber_count + other.__subscriber_count

    def __sub__(self, other):
        """Вычитание по подписчикам."""
        return self.__subscriber_count - other.__subscriber_count

    def __lt__(self, other):
        """Меньше (по подписчикам)."""
        return self.__subscriber_count < other.__subscriber_count

    def __le__(self, other):
        """Меньше или равно (по подписчикам)."""
        return self.__subscriber_count <= other.__subscriber_count

    def __gt__(self, other):
        """Больше (по подписчикам)."""
        return self.__subscriber_count > other.__subscriber_count

    def __ge__(self, other):
        """Больше или равно (по подписчикам)."""
        return self.__subscriber_count >= other.__subscriber_count

    def __eq__(self, other):
        """Равно (по подписчикам)."""
        return self.__subscriber_count == other.__subscriber_count
