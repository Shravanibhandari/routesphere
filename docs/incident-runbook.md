# Incident exercises (run and capture actual results)
- Duplicate/late GPS: run npm test; inspect gps history and latest projection. Expected: duplicate rejected, late event retained without replacing latest.
- Route outage: docker compose stop routing; try optimize in UI; inspect docker compose logs api; docker compose start routing; retry. Expected: safe failure then recovery.
- Queue backlog and notification outage: not implemented in current prototype; do not claim verified.
- RCA template: timestamp, symptoms, impact, evidence, root cause, fix, regression test, prevention.
- Backup: docker compose exec -T db pg_dump -U route -d route -Fc -f /tmp/route.dump; docker compose cp db:/tmp/route.dump ./route.dump. Keep backup outside Git. Restore into a separate test database, not the live demo.
