import json


class MockService:
    """Заглушка для объекта YouTube API (Вариант Б, без реального ключа)."""

    def __init__(self) -> None:
        self._api_name = 'youtube'
        self._version = 'v3'

    def __repr__(self) -> str:
        return f'<MockService object for {self._api_name}:{self._version}>'


class Channel:
    """Класс для ютуб-канала"""

    def __init__(self, channel_id: str) -> None:
        """Экземпляр инициализируется id канала. Данные захардкожены (Вариант Б)."""
        self.__channel_id = channel_id
        self.__title = "MoscowPython"
        self.__description = "Видеозаписи со встреч питонистов и джангистов в Москве."
        self.__url = f"https://www.youtube.com/channel/{channel_id}"
        self.__subscriber_count = 25900
        self.__video_count = 685
        self.__view_count = 2303120

    @property
    def channel_id(self) -> str:
        """Read-only атрибут: id канала."""
        return self.__channel_id

    @property
    def title(self) -> str:
        """Read-only атрибут: название канала."""
        return self.__title

    @property
    def description(self) -> str:
        """Read-only атрибут: описание канала."""
        return self.__description

    @property
    def url(self) -> str:
        """Read-only атрибут: ссылка на канал."""
        return self.__url

    @property
    def subscriber_count(self) -> int:
        """Read-only атрибут: количество подписчиков."""
        return self.__subscriber_count

    @property
    def video_count(self) -> int:
        """Read-only атрибут: количество видео."""
        return self.__video_count

    @property
    def view_count(self) -> int:
        """Read-only атрибут: общее количество просмотров."""
        return self.__view_count

    @classmethod
    def get_service(cls) -> MockService:
        """Возвращает объект для работы с YouTube API (заглушка)."""
        return MockService()

    def print_info(self) -> None:
        """Выводит в консоль информацию о канале."""
        print(f"Канал: {self.__title}")
        print(f"ID: {self.__channel_id}")
        print(f"Описание: {self.__description}")
        print(f"URL: {self.__url}")
        print(f"Подписчики: {self.__subscriber_count}")
        print(f"Всего просмотров: {self.__view_count}")
        print(f"Видео: {self.__video_count}")

    def to_json(self, filename: str) -> None:
        """Сохраняет значения атрибутов экземпляра в JSON-файл."""
        data = {
            'channel_id': self.__channel_id,
            'title': self.__title,
            'description': self.__description,
            'url': self.__url,
            'subscriber_count': self.__subscriber_count,
            'video_count': self.__video_count,
            'view_count': self.__view_count,
                
    def __str__(self) -> str:
        """Неформальное представление канала."""
        return f"{self.__title} ({self.__url})"

    def __add__(self, other):
        """Сложение каналов по количеству подписчиков."""
        return self.__subscriber_count + other.__subscriber_count

    def __sub__(self, other):
        """Вычитание каналов по количеству подписчиков."""
        return self.__subscriber_count - other.__subscriber_count

    def __lt__(self, other):
        """Меньше чем (по подписчикам)."""
        return self.__subscriber_count < other.__subscriber_count

    def __le__(self, other):
        """Меньше или равно (по подписчикам)."""
        return self.__subscriber_count <= other.__subscriber_count

    def __gt__(self, other):
        """Больше чем (по подписчикам)."""
        return self.__subscriber_count > other.__subscriber_count

    def __ge__(self, other):
        """Больше или равно (по подписчикам)."""
        return self.__subscriber_count >= other.__subscriber_count

    def __eq__(self, other):
        """Равно (по подписчикам)."""
        return self.__subscriber_count == other.__subscriber_cou
        nt
        }
        with open(filename, 'w', encoding='utf-8') as file:
            json.dump(data, file, ensure_ascii=False, indent=4)
