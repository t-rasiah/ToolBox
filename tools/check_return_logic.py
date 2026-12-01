"""Kleiner isolierter PDCA-Check für T18, ohne Django-Installation.
Lädt nur take_back aus dem tatsächlichen Service-Quelltext, ohne Dekorator.
Datenbank, Rollen und Zeit sind Test-Doubles. Kein Ersatz für Django-TestCase.
"""
import ast
from datetime import datetime, timedelta, timezone
from pathlib import Path
from types import SimpleNamespace


class ValidationError(Exception):
    pass


def main():
    # Den aktuellen Code prüfen, keine nachgeschriebene Geschäftsregel testen.
    source = Path(__file__).resolve().parents[1] / 'lending' / 'services.py'
    module = ast.parse(source.read_text(encoding='utf-8'))
    function = next(n for n in module.body if isinstance(n, ast.FunctionDef) and n.name == 'take_back')
    function.decorator_list = []
    issued = datetime(2026, 12, 12, 10, tzinfo=timezone.utc)
    # Minimaler Datensatz, dessen Statusänderung wir beobachten.
    row = SimpleNamespace(status='issued', issued_at=issued, tool_id=1, condition='', returned_at=None, save=lambda **kwargs: None)
    env = {
        'require_role': lambda *args: None,
        'Reservation': SimpleNamespace(objects=SimpleNamespace(get=lambda **kw: row), Status=SimpleNamespace(ISSUED='issued', RETURNED='returned'), Condition=SimpleNamespace(values=['ok','damaged','incomplete'], OK='ok')),
        'timezone': SimpleNamespace(now=lambda: issued - timedelta(minutes=1)),
        'ValidationError': ValidationError,
    }
    exec(compile(ast.Module(body=[function], type_ignores=[]), str(source), 'exec'), env)
    try:
        env['take_back'](None, 1, 'ok')
    except ValidationError:
        if row.status == 'issued' and row.returned_at is None:
            print('T18 isoliert: PASS – Rücknahme vor Ausgabe abgelehnt; Zustand unverändert.')
            return 0
    print('T18 isoliert: FAIL – Rücknahme vor Ausgabe wurde nicht sicher abgelehnt.')
    return 1


if __name__ == '__main__':
    raise SystemExit(main())
