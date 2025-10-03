import pytest
from app.pii_masker import mask_pii

def test_email_redaction():
    msg = "My email is alice@example.com"
    masked = mask_pii(msg, "redact")
    assert "<<REDACTED:EMAIL>>" in masked

def test_phone_fpe():
    msg = "Call me at 9876543210"
    masked = mask_pii(msg, "fpe")
    assert masked.endswith("3210")

def test_aadhaar_hash():
    msg = "My Aadhaar is 1234 5678 9012"
    masked = mask_pii(msg, "hash")
    assert len(masked) >= 10
