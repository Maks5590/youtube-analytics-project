class Channel:
    """Класс для ютуб-канала"""

    def __init__(self, channel_id: str) -> None:
        """Экземпляр инициализируется id канала. Данные захардкожены для демонстрации."""
        self.channel_id = channel_id
        
        # Захардкоженные данные для демонстрации (вместо API)
        self.title = "MoscowPython"
        self.description = "Видеозаписи со встреч питонистов и джангистов в Москве и не только."
        self.custom_url = "@moscowdjangoru"
        self.published_at = "2012-07-13T09:48:44Z"
        self.country = "RU"
        self.view_count = 2303120
        self.subscriber_count = 25900
        self.video_count = 685

    def print_info(self) -> None:
        """Выводит в консоль информацию о канале."""
        print(f"Канал: {self.title}")
        print(f"ID: {self.channel_id}")
        print(f"Описание: {self.description}")
        print(f"URL: {self.custom_url}")
        print(f"Подписчики: {self.subscriber_count}")
        print(f"Всего просмотров: {self.view_count}")
        print(f"Видео: {self.video_count}")
        print(f"Страна: {self.country}")
