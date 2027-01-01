import unittest
from workflows import Scheduler, State, retrieve
class Tests(unittest.TestCase):
    def setUp(self):self.s=Scheduler();self.a=self.s.propose('demo','2027-01-20T09:00')
    def test_pending(self):self.assertEqual(self.a.state,State.PENDING);self.assertEqual(self.s.calendar,{})
    def test_confirm(self):self.s.confirm(self.a);self.assertEqual(self.s.calendar['demo'],self.a.slot)
    def test_repeat_confirm(self):self.s.confirm(self.a);self.s.confirm(self.a);self.assertEqual(len(self.s.calendar),1)
    def test_changed_slot(self):
        b=self.s.propose('demo','2027-01-22T09:00');self.assertEqual(b.state,State.PENDING)
        with self.assertRaises(ValueError):self.s.confirm(self.a)
    def test_cancel(self):
        self.s.cancel(self.a);self.assertEqual(self.a.state,State.CANCELLED)
        with self.assertRaises(ValueError):self.s.confirm(self.a)
    def test_bad_date(self):
        with self.assertRaises(ValueError):self.s.propose('demo','not-a-date')
    def test_missing_id(self):
        with self.assertRaises(ValueError):self.s.propose('','2027-01-20T09:00')
    def test_billing(self):self.assertEqual(retrieve('bill invoice')['source'],'billing')
    def test_appointment(self):self.assertEqual(retrieve('reschedule appointment')['source'],'appointments')
    def test_insurance(self):self.assertEqual(retrieve('insurance coverage')['source'],'insurance')
    def test_privacy(self):self.assertEqual(retrieve('privacy data')['source'],'privacy')
    def test_unknown(self):self.assertIsNone(retrieve('unrelated query')['source'])
    def test_ambiguous(self):self.assertIsNone(retrieve('billing insurance')['source'])
    def test_empty(self):self.assertIsNone(retrieve('')['source'])
    def test_conflict(self):
        self.s.confirm(self.a)
        b=self.s.propose('other','2027-01-20T09:00:00')
        with self.assertRaises(ValueError): self.s.confirm(b)
        self.assertEqual(b.state,State.PENDING)
        self.assertNotIn('other',self.s.calendar)
    def test_date_without_time(self):
        with self.assertRaises(ValueError): self.s.propose('demo','2027-01-20')
    def test_offset_rejected(self):
        with self.assertRaises(ValueError): self.s.propose('demo','2027-01-20T09:00+01:00')
    def test_ticket_immutable(self):
        from dataclasses import FrozenInstanceError
        with self.assertRaises(FrozenInstanceError): self.a.slot='2027-01-21T09:00'
    def test_rebook_frees_old_slot(self):
        self.s.confirm(self.a)
        self.s.confirm(self.s.propose('demo','2027-01-21T09:00'))
        other=self.s.propose('other','2027-01-20T09:00')
        self.s.confirm(other)
        self.assertEqual(other.state,State.CHANGED)
if __name__=='__main__' :unittest.main(verbosity=2)
