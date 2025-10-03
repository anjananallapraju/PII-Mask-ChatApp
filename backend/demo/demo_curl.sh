#!/bin/bash
curl -X POST http://localhost:8000/chat \
  -H "Content-Type: application/json" \
  -d '{"message":"My PAN is ABCDE1234F and phone 9876543210","strategy":"redact"}'
