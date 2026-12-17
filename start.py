"""Run Blogicum locally. No network connection required in the portable build."""
import json
import os
from pathlib import Path
import shutil
import sys
import threading
import webbrowser
from datetime import datetime, timezone

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / 'blogicum'))
os.environ['DJANGO_SETTINGS_MODULE'] = 'blogicum.settings'


def prepare():
    import django
    django.setup()
    from django.core.management import call_command
    from django.db import transaction
    from django.contrib.auth.models import User
    from blog.models import Post

    call_command('migrate', interactive=False, verbosity=0)
    call_command('check')
    demo = ROOT / 'demo'
    with transaction.atomic():
        if User.objects.exists() or Post.objects.exists():
            return
        author = User.objects.create_user('test1', password=None)
        for row in json.loads((demo / 'posts.json').read_text(encoding='utf8')):
            target = ROOT / 'blogicum' / 'media' / row['image']
            target.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(demo / target.name, target)
            row['pub_date'] = datetime.fromisoformat(row['pub_date']).replace(tzinfo=timezone.utc)
            Post.objects.create(author=author, **row)


def main():
    from django.contrib.staticfiles.handlers import StaticFilesHandler
    from django.core.wsgi import get_wsgi_application
    from django.core.servers.basehttp import ThreadedWSGIServer, WSGIRequestHandler

    prepare()
    with ThreadedWSGIServer(('127.0.0.1', 0), WSGIRequestHandler) as server:
        server.set_app(StaticFilesHandler(get_wsgi_application()))
        url = f'http://127.0.0.1:{server.server_port}/'
        print(f'Blogicum: {url}   |   Ctrl+C to stop', flush=True)
        if '--no-browser' not in sys.argv:
            threading.Timer(0.5, webbrowser.open, args=(url,)).start()
        try:
            server.serve_forever()
        except KeyboardInterrupt:
            pass


if __name__ == '__main__':
    main()
