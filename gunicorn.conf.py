"""Gunicorn settings for the web container.

Static files and media are served by Caddy, so gunicorn only handles Django views.

Workers are threaded (gthread) because the progress page keeps a Server-Sent Events
stream open (stash/<guid>/stream/) for as long as the item is being processed, and each
open stream holds one thread. Sync workers would let a couple of open progress tabs
block every other request; with threads they only take a slot of the pool.
"""

import os

bind = os.environ.get('GUNICORN_BIND', '0.0.0.0:8000')
worker_class = 'gthread'
workers = int(os.environ.get('GUNICORN_WORKERS', '2'))
threads = int(os.environ.get('GUNICORN_THREADS', '16'))

# With gthread this is how long a worker may go without reporting back to the master,
# not a per-request limit - long SSE streams are not cut off by it.
timeout = int(os.environ.get('GUNICORN_TIMEOUT', '120'))
graceful_timeout = 30
keepalive = 5

# Recycle workers now and then so slow memory growth cannot pile up over weeks
max_requests = int(os.environ.get('GUNICORN_MAX_REQUESTS', '1000'))
max_requests_jitter = 100

accesslog = '-'
errorlog = '-'
loglevel = os.environ.get('GUNICORN_LOG_LEVEL', 'info')
