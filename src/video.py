class Video:
    """Class for representing a YouTube video."""

    _DATA = {
        'AWX4JnAnjBE': {
            'title': 'GIL в Python: зачем он нужен и как с этим жить',
            'url': 'https://www.youtube.com/watch?v=AWX4JnAnjBE',
            'view_count': 120000,
            'like_count': 5000,
        },
        '4fObz_qw9u4': {
            'title': 'MoscowPython Meetup 78 - вступление',
            'url': 'https://www.youtube.com/watch?v=4fObz_qw9u4',
            'view_count': 50000,
            'like_count': 2000,
        },
    }

    def __init__(self, video_id: str) -> None:
        """Initialize with video_id, load data from _DATA."""
        self.__video_id = video_id
        try:
            data = self._DATA[video_id]
            self.__title = data.get('title')
            self.__url = data.get('url')
            self.__view_count = data.get('view_count')
            self.__like_count = data.get('like_count')
        except KeyError:
            self.__title = None
            self.__url = None
            self.__view_count = None
            self.__like_count = None

    @property
    def video_id(self) -> str:
        """Read-only: video id."""
        return self.__video_id

    @property
    def title(self) -> str:
        """Read-only: title."""
        return self.__title

    @property
    def url(self) -> str:
        """Read-only: url."""
        return self.__url

    @property
    def view_count(self) -> int:
        """Read-only: view count."""
        return self.__view_count

    @property
    def like_count(self) -> int:
        """Read-only: like count."""
        return self.__like_count

    def __str__(self) -> str:
        """Informal representation: title (empty string if None)."""
        return self.__title if self.__title is not None else ''


class PLVideo(Video):
    """Class for representing a video in a playlist."""

    def __init__(self, video_id: str, playlist_id: str) -> None:
        """Initialize with video_id and playlist_id."""
        super().__init__(video_id)
        self.__playlist_id = playlist_id

    @property
    def playlist_id(self) -> str:
        """Read-only: playlist id."""
        return self.__playlist_id
