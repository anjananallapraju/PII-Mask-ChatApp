import re
import hmac
import hashlib
import os
from typing import Optional, List, Callable

# Load MASK_KEY from environment (for deterministic hashing)
MASK_KEY = os.getenv("MASK_KEY", "default-secret-key-for-dev")

# --- PII Regular Expressions ---
# PII types to look for
PII_PATTERNS = {
    # Email
    "email": re.compile(r"[\w\.-]+@[\w\.-]+\.\w+"), 
    # Phone: US or +91 format with optional separators (simplified)
    "phone": re.compile(r"(?:\+\d{1,3}[ -])?(?:\(?\d{2,5}\)?[-.\s]?\d{2,5}[-.\s]?\d{2,5}|\d{7,15})"),
    # Aadhaar: 12 digits, may include spaces
    "aadhaar": re.compile(r"\b\d{4}\s?\d{4}\s?\d{4}\b"),
    # PAN: 5 letters, 4 digits, 1 letter (India)
    "pan": re.compile(r"\b[A-Z]{5}[0-9]{4}[A-Z]{1}\b", re.IGNORECASE),
    # Credit Card Like sequences: 13-19 digits with optional separators
    "credit_card": re.compile(r"\b(?:\d[ -]*?){13,19}\b"),
}


# --- Helper Functions ---

def _hmac_hash(key: str, value: str, length: int = 12) -> str:
    """Deterministic HMAC-SHA256 hash, truncated to length characters (hex)"""
    key_bytes = key.encode("utf-8")
    msg = value.encode("utf-8")
    digest = hmac.new(key_bytes, msg, hashlib.sha256).hexdigest()
    return digest[:length].upper()

def _preserve_separators(original: str, replacement_chars: str) -> str:
    """Inserts non-digit separators from the original string back into the masked digits."""
    out = []
    digits = "".join(c for c in original if c.isdigit())
    
    # Simple check to ensure we have enough replacement chars
    if len(replacement_chars) < len(digits):
        # Fallback to redaction if masking fails unexpectedly (should not happen for FPE)
        return redact_value(original, "GENERIC_ERROR") 

    di = 0 # Replacement index
    for c in original:
        if c.isdigit():
            if di < len(replacement_chars):
                out.append(replacement_chars[di])
                di += 1
            else:
                out.append('X') # Should not happen if masking logic is correct
        else:
            out.append(c)
            
    return "".join(out)


# --- Masking Strategies ---

def redact_value(piitype: str, value: str) -> str:
    return f"<<REDACTED: {piitype.upper()}>>"

def hash_value(piitype: str, value: str) -> str:
    """Uses deterministic hashing based on MASK_KEY"""
    return f"HASH:{_hmac_hash(MASK_KEY, value, 16)}" 

def fpe_value(piitype: str, value: str) -> str:
    """Format-preserving-esque masking (Conservative, but useful in demos)"""
    digits = re.sub(r"\D", "", value)
    
    # Credit Card Masking (First 6, Last 4)
    if piitype == "credit_card":
        if len(digits) < 10:
            return redact_value(piitype, value)
        
        first6 = digits[:6]
        last4 = digits[-4:]
        middle_len = len(digits) - 10
        middle = 'X' * middle_len
        masked_digits = first6 + middle + last4
        return _preserve_separators(value, masked_digits)

    # Aadhaar Masking (Last 4 visible)
    elif piitype == "aadhaar":
        if len(digits) != 12:
            return redact_value(piitype, value)
        # Assuming format 4-4-4
        masked = "XXXX XXXX " + digits[-4:]
        return masked 

    # PAN Masking (Show first/last letters)
    elif piitype == "pan":
        if len(digits) != 10:
            return redact_value(piitype, value)
        # Example: ABCDE1234F -> AXXXXXX4F
        masked = value[0] + ('X' * 8) + value[-1]
        return masked.upper()

    # Email Masking
    elif piitype == "email":
        try:
            local, domain = value.split("@")
            # Show first letter of local, mask the rest
            local_mask = local[0] + ("X" * max(1, len(local) - 1))
            return f"{local_mask}@{domain}"
        except Exception:
            return redact_value(piitype, value)
    
    # Phone Masking (Show Last 4 digits only)
    elif piitype == "phone":
        if len(digits) < 7:
            return redact_value(piitype, value)
            
        masked_digits = 'X' * (len(digits) - 4) + digits[-4:]
        return _preserve_separators(value, masked_digits)

    # Fallback
    return redact_value(piitype, value)


# --- Main Masking Function ---

def mask_pii(text: str, strategy: str = "redact", types: Optional[list] = None) -> str:
    """Mask PII in the text, strategy in ('redact', 'hash', 'fpe')."""
    
    replacer: Callable[[str, str], str]
    
    if strategy == "redact":
        replacer = lambda t, v: redact_value(t, v)
    elif strategy == "hash":
        replacer = lambda t, v: hash_value(t, v)
    elif strategy == "fpe":
        replacer = lambda t, v: fpe_value(t, v)
    else:
        # Default to redact if an unknown strategy is passed
        replacer = lambda t, v: redact_value(t, v) 

    out = text
    
    # If no types specified, check all supported types
    if types is None:
        types_to_mask = PII_PATTERNS.keys()
    else:
        types_to_mask = types

    # Iterate through types and replace PII
    for t in types_to_mask:
        pattern = PII_PATTERNS.get(t)
        if not pattern:
            continue
            
        def sub(match: re.Match) -> str:
            original = match.group(0)
            masked = replacer(t, original)
            return masked

        out = pattern.sub(sub, out)

    return out

# Simple demo for testing the file load (Run: python pii_masker.py)
if __name__ == "__main__":
    sample = "Contact me at john.doe@example.com or +91 98765 43210. My PAN is ABCDE1234F."
    print(f"Original: {sample}")
    print(f"Redact: {mask_pii(sample, 'redact')}")
    print(f"Hash: {mask_pii(sample, 'hash')}")
    print(f"FPE: {mask_pii(sample, 'fpe')}")