
from engine import should_escalate

def test_low_confidence():
    r=should_escalate({},0.5,0,"billing")
    assert r[0]==True

def test_negative_sentiment():
    r=should_escalate({},0.9,-0.7,"billing")
    assert r[0]==True

def test_cancel():
    r=should_escalate({},0.9,0,"service_cancellation")
    assert r[0]==True
