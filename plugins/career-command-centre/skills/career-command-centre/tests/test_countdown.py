import unittest
from datetime import datetime, timezone
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'scripts'))
from interview_clock import plan, calendar

class ClockTests(unittest.TestCase):
    def setUp(self):
        self.now = datetime(2027,4,1,tzinfo=timezone.utc)
    def test_dst(self):
        result = plan('2027-04-05T10:00','Australia/Melbourne','Australia/Perth',self.now)
        self.assertEqual(result['interview'],'2027-04-05T00:00:00+00:00')
        self.assertEqual([r['local'][11:16] for r in result['steps']],['08:00','08:00','07:00'])
        self.assertEqual(calendar(result,'case1',0,self.now).count('BEGIN:VALARM'),3)
    def test_invalid_local(self):
        for value in ['2027-04-04T02:30','2027-10-03T02:30','2027-04-01','2027-04-05T02:30+05:00']:
            with self.assertRaises(ValueError):
                plan(value,'Australia/Melbourne','UTC',self.now)
    def test_short_notice(self):
        for hour,count in [(0,0),(1,0),(2,1),(23,1)]:
            result=plan(f'2027-04-01T{hour:02}:00','UTC','UTC',self.now)
            self.assertEqual(len(result['steps']),count)
        self.assertTrue(plan('2027-04-01T04:00','UTC','UTC',self.now)['steps'][0]['quiet'])
    def test_revision(self):
        for rev in range(3):
            result=plan(f'2027-04-0{4+rev}T11:00','UTC','UTC',self.now)
            body=calendar(result,'case1',rev,self.now)
            self.assertIn('UID:case1-24@career-centre',body)
            self.assertIn(f'SEQUENCE:{rev}',body)
            self.assertEqual(body,calendar(result,'case1',rev,self.now))
