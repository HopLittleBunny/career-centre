"""Compute interview checkpoints locally. Never sends or schedules anything."""
import argparse
import json
import re
from datetime import datetime, timezone, timedelta
from zoneinfo import ZoneInfo

UTC = timezone.utc
STEPS = {48:'Choose two examples and practise one difficult question.',
         24:'Rehearse without hints. Review one gap and check logistics.',
         1:'Review your opening and evidence. Check the link and sound.'}


def plan(local, zone, home, now):
    if not re.fullmatch(r'\d{4}-\d\d-\d\dT\d\d:\d\d',local) or now.tzinfo is None:
        raise ValueError('Use YYYY-MM-DDTHH:MM and an aware clock')
    wall = datetime.fromisoformat(local)
    origin, target = ZoneInfo(zone), ZoneInfo(home)
    options = {wall.replace(tzinfo=origin, fold=f).astimezone(UTC) for f in (0,1)}
    valid = [v for v in options if v.astimezone(origin).replace(tzinfo=None)==wall]
    if len(valid)!=1:
        raise ValueError('Ambiguous or missing time. Confirm the UTC appointment.')
    start = valid[0]
    rows = []
    for hours,action in STEPS.items():
        at = start - timedelta(hours=hours)
        if at <= now.astimezone(UTC):
            continue
        here = at.astimezone(target)
        rows.append(dict(hours=hours, utc=at.isoformat(), local=here.isoformat(),
                         quiet=not 7 <= here.hour < 22, action=action))
    return dict(interview=start.isoformat(), zone=zone, home=home,
                local=start.astimezone(target).isoformat(), steps=rows)


def calendar(result, key, revision, now, include_quiet=False):
    if not re.fullmatch('[a-zA-Z0-9-]{1,36}',key) or revision < 0:
        raise ValueError('Use an opaque event ID and a nonnegative revision')
    def stamp(dt):
        return dt.astimezone(UTC).strftime('%Y%m%dT%H%M%SZ')
    lines=['BEGIN:VCALENDAR','VERSION:2.0','PRODID:-//Career Centre//Practice//EN']
    for row in result['steps']:
        if row['quiet'] and not include_quiet:
            continue
        lines.extend(['BEGIN:VEVENT',f"UID:{key}-{row['hours']}@career-centre",
                      f'SEQUENCE:{revision}', 'DTSTAMP:'+stamp(now),
                      'DTSTART:'+stamp(datetime.fromisoformat(row['utc'])),
                      'DURATION:PT10M','TRANSP:TRANSPARENT','CLASS:PRIVATE',
                      'SUMMARY:Interview preparation','DESCRIPTION:'+row['action'],
                      'BEGIN:VALARM','TRIGGER:PT0S','ACTION:DISPLAY',
                      'DESCRIPTION:Review your preparation plan','END:VALARM','END:VEVENT'])
    if 'BEGIN:VEVENT' not in lines:
        raise ValueError('No eligible reminders')
    return '\r\n'.join(lines+['END:VCALENDAR',''])


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    for name in ('local','zone','home'):
        parser.add_argument(name)
    parser.add_argument('--ics')
    parser.add_argument('--key')
    parser.add_argument('--revision',type=int,default=0)
    parser.add_argument('--include-quiet',action='store_true')
    args=parser.parse_args()
    now=datetime.now(UTC)
    result=plan(args.local,args.zone,args.home,now)
    print(json.dumps(result,indent=2))
    if args.ics:
        body=calendar(result,args.key or '',args.revision,now,args.include_quiet)
        with open(args.ics,'x',encoding='utf-8',newline='') as out:
            out.write(body)
