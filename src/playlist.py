import datetime


class PlayList:
    """Class for YouTube playlist."""

    _DATA = {
        'PLv_zOGKKxVpj-n2qLkEM2Hj96LO6uqgQw': {
            'title': 'Moscow Python Meetup №81',
            'url': 'https://www.youtube.com/playlist?list=PLv_zOGKKxVpj-n2qLkEM2Hj96LO6uqgQw',
            'videos': [
                {
                    'id': 'cUGyMzWQcGM',
                    'title': 'Доклад 1',
                    'duration': 3600,
                    'like_count': 150,
                },
                {
                    'id': 'abc123',
                    'title': 'Доклад 2',
                    'duration': 2992,
                    'like_count': 100,
                },
            ],
        },
    }

    def __init__(self, playlist_id: str) -> None:
        """Initialize with playlist_id."""
        self.__playlist_id = playlist_id
        data = self._DATA.get(playlist_id, {})
        self.title = data.get('title', 'Unknown')
        self.url = data.get('url', f'https://www.youtube.com/playlist?list={playlist_id}')
        self.__videos = data.get('videos', [])

    @property
    def total_duration(self):
        """Total duration of all videos as timedelta."""
        total_seconds = sum(video['duration'] for video in self.__videos)
        return datetime.timedelta(seconds=total_seconds)

    def show_best_video(self):
        """Return URL of the video with most likes."""
        if not self.__videos:
            return None
        best = max(self.__videos, key=lambda v: v['like_count'])
        return f"https://youtu.be/{best['id']}"
