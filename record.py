"""Optional local SQLite archive for MQTT mode. No extra packages."""
import json, sqlite3, time
from urllib.request import build_opener, ProxyHandler
from pathlib import Path

def record(db, sample):
    if not sample.get('ts'):
        return
    db.execute('INSERT OR IGNORE INTO route VALUES(?,?,?,?,?,?,?,?)',
               tuple(sample[k] for k in ('ts','lat','lon','speed','total','radius','locked','alert')))
    db.commit()

def setup(db):
    db.execute('CREATE TABLE IF NOT EXISTS route(utc_ms INTEGER PRIMARY KEY, latitude REAL, longitude REAL, speed_kmh REAL, trip_m REAL, radius_m REAL, locked INTEGER, alert TEXT)')

if __name__ == '__main__':
    db=sqlite3.connect(Path(__file__).with_name('route.sqlite3'))
    setup(db)
    local=build_opener(ProxyHandler({}))
    print('Recording simulated positions to route.sqlite3. Stop with Ctrl+C.')
    try:
        while True:
            try:
                with local.open('http://127.0.0.1:1882/position',timeout=3) as r:
                    record(db,json.load(r))
            except (OSError,ValueError,KeyError) as exc:
                print('Waiting for dashboard:',exc)
            time.sleep(0.75)
    except KeyboardInterrupt:
        pass
    finally:
        db.close()
