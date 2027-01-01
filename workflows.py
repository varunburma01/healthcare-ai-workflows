"""Fictional appointment workflow and grounded policy lookup. No clinical decisions."""
from dataclasses import dataclass
from datetime import datetime
from enum import Enum
import re
POLICIES={"billing":("billing bill invoice payment","For the fictional invoice, contact the demo billing desk."),"appointments":("appointment reschedule cancel booking","Changes require explicit confirmation."),"insurance":("insurance coverage benefits insurer","Ask the insurer about benefits; do not infer coverage."),"privacy":("privacy records data contact","Use the demo staff channel for record requests.")}
def retrieve(question):
    if not isinstance(question,str) or not question.strip(): return {"source":None,"answer":"Ask a policy question."}
    tokens=set(re.findall(r"[a-z]+",question.lower()))
    ranked=sorted(((len(tokens & set(words.split())),key,answer) for key,(words,answer) in POLICIES.items()),reverse=True)
    if not ranked[0][0] or ranked[0][0]==ranked[1][0]: return {"source":None,"answer":"Insufficient or ambiguous evidence. Refer to staff."}
    _,key,answer=ranked[0];return {"source":key,"answer":answer}
class State(str,Enum): PENDING="awaiting_confirmation"; CHANGED="simulated_update"; CANCELLED="cancelled"
@dataclass(frozen=True)
class Request:
    appointment_id:str
    slot:str
    state:State=State.PENDING
class Scheduler:
    def __init__(self):self.requests={};self.calendar={}
    def propose(self,appointment_id,slot):
        if not isinstance(appointment_id,str) or not appointment_id.strip(): raise ValueError("Appointment ID required")
        if not isinstance(slot, str) or 'T' not in slot:
            raise ValueError("Use an ISO local date and time")
        parsed = datetime.fromisoformat(slot)
        if parsed.tzinfo is not None:
            raise ValueError("Demo uses local times without timezone offsets")
        slot = parsed.isoformat(timespec="seconds")
        appointment_id = appointment_id.strip()
        ticket=Request(appointment_id,slot); self.requests[appointment_id]=ticket; return ticket
    def confirm(self,ticket):
        if self.requests.get(ticket.appointment_id) is not ticket: raise ValueError("Stale confirmation")
        if ticket.state is State.CANCELLED: raise ValueError("Cancelled request")
        if ticket.state is State.CHANGED:
            return ticket
        if any(key != ticket.appointment_id and slot == ticket.slot for key, slot in self.calendar.items()):
            raise ValueError("Slot already reserved")
        self.calendar[ticket.appointment_id]=ticket.slot
        object.__setattr__(ticket, "state", State.CHANGED)
        return ticket
    def cancel(self,ticket):
        if self.requests.get(ticket.appointment_id) is not ticket or ticket.state is not State.PENDING:raise ValueError("Only active pending requests may be cancelled")
        object.__setattr__(ticket, "state", State.CANCELLED)
if __name__=='__main__':
    scheduler=Scheduler();ticket=scheduler.propose('example','2027-01-20T09:00');print(ticket);print(scheduler.confirm(ticket));print(retrieve('billing invoice'))
