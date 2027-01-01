"""AI-assisted healthcare workflow starter. Fictional records, no real PHI.
Demonstrates text-based appointment intake, local policy retrieval, and confirmation.
Not a voice interface, clinical system, LLM, or live billing RAG service.
Run python workflows.py for small local assertions and examples.
"""
POLICIES={"billing":"For a fictional bill, contact the demo billing desk.","appointments":"Appointment changes require explicit confirmation.","insurance":"Ask the insurer about benefits; do not infer coverage."}

def retrieve(question):
    words=set(question.lower().split())
    matches=[(len(words & set((k+' '+v.lower()).split())),k,v) for k,v in POLICIES.items()]
    score,key,text=max(matches)
    return {"source":key,"answer":text} if score else {"source":None,"answer":"No matching policy. Refer to staff."}

def request_change(appointment_id, proposed_slot, confirmed=False):
    if not appointment_id or not proposed_slot: raise ValueError("Required fields missing")
    return {"appointment":appointment_id,"slot":proposed_slot,"status":"simulated update" if confirmed else "awaiting confirmation"}

if __name__=="__main__":
    assert request_change('demo-1','2027-01-20T09:00')['status']=='awaiting confirmation'
    assert retrieve('billing')['source']=='billing'
    print(request_change('demo-1','2027-01-20T09:00'))
    print(retrieve('billing'))
