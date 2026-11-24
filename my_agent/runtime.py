"""Offline, resumable saved-evidence manager. No external action adapters."""
from __future__ import annotations

import argparse
import hashlib
import json
import os
from pathlib import Path
import sqlite3
import sys
import uuid
from datetime import datetime, timezone

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from tools.select_opportunity import assess_ledger

SOURCES = (
    'research/ledger/v1/candidate_claim_ledger.v1.json',
    'research/validation/validate_to_build_decision_contract_v1.md',
    'tools/select_opportunity.py',
    'tools/validate_candidate_claim_ledger.py',
)


def now():
    return datetime.now(timezone.utc).isoformat()


class Runtime:
    """One-owner local CLI; SQL transactions serialize task advancement.

    This is deterministic orchestration, not an LLM, hosted service or owner
    authentication boundary. No arbitrary command, file, URL or effect tool.
    """

    def __init__(self, database: Path, source_root: Path = ROOT):
        self.root = source_root.resolve()
        database = Path(database).absolute()
        # ponytail: local single-process transactions; durable shared runtime
        # needs a separately qualified store and authenticated owner boundary.
        if database.is_symlink():
            raise ValueError('State database must not be a symlink')
        database.parent.mkdir(parents=True, exist_ok=True, mode=0o700)
        descriptor = os.open(database, os.O_CREAT | os.O_EXCL | os.O_WRONLY, 0o600) if not database.exists() else None
        if descriptor is not None:
            os.close(descriptor)
        self.db = sqlite3.connect(str(database), timeout=10)
        self.db.row_factory = sqlite3.Row
        self.db.executescript('''
            CREATE TABLE IF NOT EXISTS tasks (
                id TEXT PRIMARY KEY, goal TEXT NOT NULL, status TEXT NOT NULL,
                stage TEXT NOT NULL, snapshot TEXT NOT NULL, result TEXT,
                blocker TEXT, version INTEGER NOT NULL DEFAULT 0,
                created_at TEXT NOT NULL, updated_at TEXT NOT NULL);
            CREATE TABLE IF NOT EXISTS events (
                id INTEGER PRIMARY KEY, task_id TEXT NOT NULL, kind TEXT NOT NULL,
                detail TEXT NOT NULL, created_at TEXT NOT NULL);
        ''')

    def close(self):
        self.db.close()

    def _capture(self):
        captured = {}
        for name in SOURCES:
            path = self.root / name
            if path.is_symlink() or not path.resolve().is_relative_to(self.root):
                raise ValueError(f'Unsafe source path: {name}')
            raw = path.read_bytes()
            text = raw.decode('utf-8')
            captured[name] = {'sha256': hashlib.sha256(raw).hexdigest(), 'text': text}
        # Validate before committing a task. Invalid input cannot create results.
        assess_ledger(json.loads(captured[SOURCES[0]]['text']))
        return captured

    def _event(self, task_id, kind, detail):
        self.db.execute('INSERT INTO events(task_id,kind,detail,created_at) VALUES (?,?,?,?)',
                        (task_id, kind, json.dumps(detail), now()))

    def start(self, goal):
        if not isinstance(goal, str) or not goal.strip() or len(goal) > 2000:
            raise ValueError('Goal must contain 1–2000 characters')
        snapshot = self._capture()
        task_id = str(uuid.uuid4())
        with self.db:
            self.db.execute('INSERT INTO tasks(id,goal,status,stage,snapshot,created_at,updated_at) VALUES (?,?,?,?,?,?,?)',
                            (task_id, goal.strip(), 'PENDING', 'ASSESS', json.dumps(snapshot), now(), now()))
            self._event(task_id, 'CREATED', {'source_hashes': {k: v['sha256'] for k, v in snapshot.items()}})
        return self.get(task_id)

    def _row(self, task_id):
        row = self.db.execute('SELECT * FROM tasks WHERE id=?', (task_id,)).fetchone()
        if row is None:
            raise ValueError('Unknown task')
        return row

    def get(self, task_id):
        row = dict(self._row(task_id))
        snap = json.loads(row.pop('snapshot'))
        row['sources'] = [{'path': k, 'sha256': v['sha256']} for k, v in snap.items()]
        row['result'] = json.loads(row['result']) if row['result'] else None
        row['external_actions_enabled'] = False
        row['events'] = [dict(x) | {'detail': json.loads(x['detail'])} for x in self.db.execute(
            'SELECT kind,detail,created_at FROM events WHERE task_id=? ORDER BY id', (task_id,))]
        return row

    def step(self, task_id):
        # One deterministic stage per atomic transaction. A crash rolls back
        # incomplete state/event writes; no network effects can occur here.
        self.db.execute('BEGIN IMMEDIATE')
        try:
            row = self._row(task_id)
            if row['status'] in ('COMPLETED', 'BLOCKED'):
                self.db.commit()
                return self.get(task_id)
            snapshot = json.loads(row['snapshot'])
            try:
                current = self._capture()
                if any(snapshot[k]['sha256'] != current[k]['sha256'] for k in SOURCES):
                    raise ValueError('Source version changed; start a new task, historical snapshot preserved')
                if row['stage'] == 'ASSESS':
                    assessments = assess_ledger(json.loads(snapshot[SOURCES[0]]['text']))
                    result = {'assessments': assessments, 'build_eligible_count': sum(
                        x['outcome'] == 'BUILD_ELIGIBLE' for x in assessments),
                        'product_build_handoff': None, 'market_research_rerun': False,
                        'verification_scope': 'saved evidence replay only',
                        'freshness': 'not independently reverified; canonical evidence classifications preserved'}
                    status, stage = 'RUNNING', 'REPORT'
                elif row['stage'] == 'REPORT':
                    result = json.loads(row['result'])
                    result['next_safe_action'] = 'Owner review of saved outcomes and blockers; no product selected'
                    status, stage = 'COMPLETED', 'DONE'
                else:
                    raise ValueError('Unsupported persisted stage')
                self.db.execute('UPDATE tasks SET status=?,stage=?,result=?,version=version+1,updated_at=? WHERE id=?',
                                (status, stage, json.dumps(result), now(), task_id))
                self._event(task_id, stage, {'status': status})
            except (OSError, ValueError, KeyError) as error:
                self.db.execute('UPDATE tasks SET status=?,blocker=?,version=version+1,updated_at=? WHERE id=?',
                                ('BLOCKED', str(error), now(), task_id))
                self._event(task_id, 'BLOCKED', {'reason': str(error)})
            self.db.commit()
        except BaseException:
            self.db.rollback()
            raise
        return self.get(task_id)

    def run(self, task_id):
        for _ in range(2):
            result = self.step(task_id)
            if result['status'] in ('COMPLETED', 'BLOCKED'):
                return result
        return result

    def search(self, task_id, query):
        if not query.strip() or len(query) > 200:
            raise ValueError('Query must contain 1–200 characters')
        snap = json.loads(self._row(task_id)['snapshot'])
        hits = []
        for name, source in snap.items():
            for number, line in enumerate(source['text'].splitlines(), 1):
                if query.casefold() in line.casefold():
                    hits.append({'path': name, 'line': number, 'text': line[:1000], 'sha256': source['sha256']})
                    if len(hits) == 20:
                        return hits
        return hits

    def request_action(self, task_id, action):
        self._row(task_id)
        with self.db:
            self._event(task_id, 'ACTION_DENIED', {'action': action[:100], 'reason': 'No effect adapters implemented'})
        return {'outcome': 'DENIED', 'external_calls': 0, 'reason': 'Non-live runtime: effect adapters absent'}


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--state', type=Path, default=Path.home() / '.local/state/hermes-earning/runtime.sqlite3')
    sub = parser.add_subparsers(dest='command', required=True)
    sub.add_parser('start').add_argument('goal')
    for command in ('step', 'resume', 'status'):
        sub.add_parser(command).add_argument('task_id')
    search = sub.add_parser('search'); search.add_argument('task_id'); search.add_argument('query')
    deny = sub.add_parser('request-action'); deny.add_argument('task_id'); deny.add_argument('action')
    args = parser.parse_args(argv)
    runtime = None
    try:
        runtime = Runtime(args.state)
        if args.command == 'start': result = runtime.start(args.goal)
        elif args.command == 'step': result = runtime.step(args.task_id)
        elif args.command == 'resume': result = runtime.run(args.task_id)
        elif args.command == 'status': result = runtime.get(args.task_id)
        elif args.command == 'search': result = runtime.search(args.task_id, args.query)
        else: result = runtime.request_action(args.task_id, args.action)
        print(json.dumps(result, indent=2, ensure_ascii=False))
        return 0
    except (OSError, ValueError, sqlite3.Error) as error:
        print(f'ERROR: {error}', file=sys.stderr)
        return 2
    finally:
        if runtime:
            runtime.close()


if __name__ == '__main__':
    raise SystemExit(main())
