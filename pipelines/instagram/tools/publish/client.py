"""A small client for social-publisher. Python 3.9+, standard library only. Copy it into a project.

    import os
    from client import SocialPublisher

    sp = SocialPublisher('https://social.opefyre.com',
                         open(os.path.expanduser('~/.config/social-publisher/keys/finkavo.key')).read().strip())

    video = sp.upload_file('reel.mp4')                 # any size up to 300 MB (multipart above 90 MB)
    cover = sp.upload_file('cover.jpg')
    post = sp.create_post({
        'account_id': 'finkavo', 'type': 'reel', 'caption': 'IRS deadlines in 30 seconds.',
        'media': [video['id']], 'cover_media_id': cover['id'],
        'options': {'share_to_feed': True, 'audio_name': 'finkavo · IRS deadlines'},
        'scheduled_at': '2026-11-03T13:00:00Z',
    }, idempotency_key='finkavo-reel-12')
    check = sp.validate(post['id'])                    # show the owner; queue only after a yes
    if not check['valid']:
        raise SystemExit('\\n'.join(check['problems']))
    sp.queue(post['id'])

    # Automations: new comments since the last event seen
    page = sp.events(type='comment.created', account_id='finkavo', after=None)
    for e in page['events']:
        ...                                            # decide, then sp.reply(..., idempotency_key=f"reply:{comment id}")
    last = page['next_after']

    # A webhook delivery: check it before trusting it
    verify_signature(callback_secret, raw_body, headers['X-Social-Signature'])

Errors raise SocialPublisherError(status, code, message, details). Requests that are safe to repeat
(reads, and writes carrying an idempotency key) are retried on network errors and 5xx.
"""
from __future__ import annotations

import hashlib
import hmac
import json
import os
import time
import urllib.error
import urllib.parse
import urllib.request
from typing import Any, Optional

PART_LIMIT = 90 * 1024 * 1024


class SocialPublisherError(Exception):
    def __init__(self, status: int, code: str, message: str, details: Any = None):
        super().__init__(f'{status} {code}: {message}')
        self.status, self.code, self.details = status, code, details


class SocialPublisher:
    def __init__(self, base_url: str, api_key: str, timeout: float = 300, attempts: int = 3):
        self.base = base_url.rstrip('/')
        self.key = api_key
        self.timeout = timeout
        self.attempts = attempts

    # ── transport ──

    def request(self, method: str, path: str, body: Any = None, raw: Optional[bytes] = None, headers: Optional[dict] = None, retry: bool = True) -> Any:
        h = {'Authorization': f'Bearer {self.key}', 'User-Agent': 'social-publisher-python/1', **(headers or {})}
        data = None
        if body is not None:
            data = json.dumps(body).encode()
            h['Content-Type'] = 'application/json'
        elif raw is not None:
            data = raw
            h['Content-Type'] = 'application/octet-stream'
        tries = self.attempts if retry else 1
        for i in range(1, tries + 1):
            req = urllib.request.Request(self.base + path, data=data, method=method, headers=h)
            try:
                with urllib.request.urlopen(req, timeout=self.timeout) as r:
                    text = r.read()
                    return json.loads(text) if text else None
            except urllib.error.HTTPError as e:
                text = e.read()
                try:
                    err = (json.loads(text) or {}).get('error', {})
                except ValueError:
                    err = {}
                if e.code >= 500 and i < tries:
                    time.sleep(2 ** i)
                    continue
                if e.code == 429 and i < tries:
                    time.sleep(int(e.headers.get('Retry-After') or 60))
                    continue
                raise SocialPublisherError(e.code, err.get('code', 'http_error'), err.get('message', text.decode(errors='replace')[:300]), err.get('details')) from None
            except (urllib.error.URLError, TimeoutError):
                if i == tries:
                    raise
                time.sleep(2 ** i)

    @staticmethod
    def _q(**params: Any) -> str:
        clean = {k: ('true' if v is True else v) for k, v in params.items() if v is not None and v is not False}
        return ('?' + urllib.parse.urlencode(clean)) if clean else ''

    @staticmethod
    def _acc(account: str) -> str:
        return urllib.parse.quote(account, safe='')

    # ── media ──

    def upload_file(self, path: str) -> dict:
        size = os.path.getsize(path)
        name = os.path.basename(path)
        if size <= PART_LIMIT:
            with open(path, 'rb') as f:
                return self.request('POST', f'/v1/media?filename={urllib.parse.quote(name)}', raw=f.read(), retry=False)['media']
        start = self.request('POST', '/v1/media/uploads', {'filename': name, 'size': size}, retry=False)
        mid, part_size, parts = start['media']['id'], start['part_size'], []
        with open(path, 'rb') as f:
            n = 1
            while True:
                chunk = f.read(part_size)
                if not chunk:
                    break
                parts.append(self.request('PUT', f'/v1/media/{mid}/parts/{n}', raw=chunk))
                n += 1
        return self.request('POST', f'/v1/media/{mid}/complete', {'parts': parts})['media']

    def import_url(self, url: str, filename: Optional[str] = None) -> dict:
        return self.request('POST', '/v1/media/import', {'url': url, **({'filename': filename} if filename else {})}, retry=False)['media']

    def get_media(self, media_id: str) -> dict:
        return self.request('GET', f'/v1/media/{media_id}')['media']

    # ── posts ──

    def create_post(self, post: dict, idempotency_key: str) -> dict:
        return self.request('POST', '/v1/posts', post, headers={'Idempotency-Key': idempotency_key})['post']

    def update_post(self, post_id: str, patch: dict) -> dict:
        return self.request('PATCH', f'/v1/posts/{post_id}', patch)['post']

    def validate(self, post_id: str) -> dict:
        return self.request('POST', f'/v1/posts/{post_id}/validate')

    def queue(self, post_id: str, scheduled_at: Optional[str] = None) -> dict:
        return self.request('POST', f'/v1/posts/{post_id}/queue', {'scheduled_at': scheduled_at} if scheduled_at else {})['post']

    def approve(self, post_id: str) -> dict:
        """Only after the owner's explicit yes."""
        return self.request('POST', f'/v1/posts/{post_id}/approve')

    def get_post(self, post_id: str) -> dict:
        return self.request('GET', f'/v1/posts/{post_id}')['post']

    def list_posts(self, status: Optional[str] = None, account_id: Optional[str] = None, limit: int = 50, before: Optional[str] = None) -> dict:
        return self.request('GET', '/v1/posts' + self._q(status=status, account_id=account_id, limit=limit, before=before))

    def cancel(self, post_id: str) -> dict:
        return self.request('POST', f'/v1/posts/{post_id}/cancel')['post']

    def reschedule(self, post_id: str, scheduled_at: str) -> dict:
        return self.request('POST', f'/v1/posts/{post_id}/reschedule', {'scheduled_at': scheduled_at})['post']

    def retry_post(self, post_id: str, scheduled_at: Optional[str] = None) -> dict:
        return self.request('POST', f'/v1/posts/{post_id}/retry', {'scheduled_at': scheduled_at} if scheduled_at else {})['post']

    # ── accounts and analytics ──

    def accounts(self) -> list:
        return self.request('GET', '/v1/accounts')['accounts']

    def post_insights(self, post_id: str, refresh: bool = False) -> dict:
        return self.request('GET', f'/v1/posts/{post_id}/insights' + self._q(refresh=refresh))

    def account_insights(self, account: str, days: int = 7) -> dict:
        return self.request('GET', f'/v1/accounts/{self._acc(account)}/insights' + self._q(days=days))

    def account_media(self, account: str, limit: int = 25, after: Optional[str] = None, insights: bool = False) -> dict:
        return self.request('GET', f'/v1/accounts/{self._acc(account)}/media' + self._q(limit=limit, after=after, insights=insights))

    def publishing_limit(self, account: str) -> dict:
        return self.request('GET', f'/v1/accounts/{self._acc(account)}/publishing-limit')

    # ── comments and DMs (writes reach people: pass an idempotency key) ──

    def comments(self, account: str, media_id: Optional[str] = None, since: Optional[str] = None, unanswered: bool = False, limit: int = 50) -> dict:
        return self.request('GET', f'/v1/accounts/{self._acc(account)}/comments' + self._q(media_id=media_id, since=since, unanswered=unanswered, limit=limit))

    def media_comments(self, account: str, media_id: str, after: Optional[str] = None) -> dict:
        return self.request('GET', f'/v1/accounts/{self._acc(account)}/media/{media_id}/comments' + self._q(after=after))

    def reply(self, account: str, comment_id: str, text: str, idempotency_key: str) -> dict:
        return self.request('POST', f'/v1/accounts/{self._acc(account)}/comments/{comment_id}/replies', {'text': text}, headers={'Idempotency-Key': idempotency_key})['comment']

    def hide_comment(self, account: str, comment_id: str, hidden: bool = True) -> dict:
        return self.request('PATCH', f'/v1/accounts/{self._acc(account)}/comments/{comment_id}', {'hidden': hidden})

    def delete_comment(self, account: str, comment_id: str) -> dict:
        return self.request('DELETE', f'/v1/accounts/{self._acc(account)}/comments/{comment_id}')

    def private_reply(self, account: str, comment_id: str, text: str, idempotency_key: str) -> dict:
        return self.request('POST', f'/v1/accounts/{self._acc(account)}/comments/{comment_id}/private-reply', {'text': text}, headers={'Idempotency-Key': idempotency_key})

    def conversations(self, account: str, limit: int = 25, after: Optional[str] = None) -> dict:
        return self.request('GET', f'/v1/accounts/{self._acc(account)}/conversations' + self._q(limit=limit, after=after))

    def messages(self, account: str, direction: Optional[str] = None, peer_id: Optional[str] = None, since: Optional[str] = None, limit: int = 50) -> dict:
        return self.request('GET', f'/v1/accounts/{self._acc(account)}/messages' + self._q(direction=direction, peer_id=peer_id, since=since, limit=limit))

    def send_message(self, account: str, message: dict, idempotency_key: str) -> dict:
        """message: {recipient_id | comment_id} and one of {text, attachment, media_id, media_share_id}; optional reply_to."""
        return self.request('POST', f'/v1/accounts/{self._acc(account)}/messages', message, headers={'Idempotency-Key': idempotency_key})

    # ── events and webhooks ──

    def events(self, after: Optional[str] = None, type: Optional[str] = None, account_id: Optional[str] = None, since: Optional[str] = None, limit: int = 50) -> dict:
        return self.request('GET', '/v1/events' + self._q(after=after, type=type, account_id=account_id, since=since, limit=limit))

    def create_webhook(self, url: str, events: Optional[list] = None, account_ids: Optional[list] = None) -> dict:
        return self.request('POST', '/v1/webhooks', {'url': url, 'events': events or ['*'], **({'account_ids': account_ids} if account_ids else {})}, retry=False)['webhook']

    def webhooks(self) -> list:
        return self.request('GET', '/v1/webhooks')['webhooks']

    def test_webhook(self, webhook_id: str) -> dict:
        return self.request('POST', f'/v1/webhooks/{webhook_id}/test', retry=False)


def verify_signature(secret: str, raw_body: str | bytes, header: Optional[str], tolerance_seconds: int = 300) -> bool:
    """X-Social-Signature: t=<unix s>,v1=<hex HMAC-SHA-256 of "t.body"> with the project's callback secret."""
    if not header:
        return False
    parts = dict(p.split('=', 1) for p in header.split(',') if '=' in p)
    t, sig = parts.get('t', ''), parts.get('v1', '')
    if not t.isdigit() or abs(time.time() - int(t)) > tolerance_seconds:
        return False
    body = raw_body.decode() if isinstance(raw_body, bytes) else raw_body
    want = hmac.new(secret.encode(), f'{t}.{body}'.encode(), hashlib.sha256).hexdigest()
    return hmac.compare_digest(want, sig)
