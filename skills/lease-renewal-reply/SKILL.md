---
name: lease-renewal-reply
description: "Checks a renewal reply against the offer. Use when responding to a lease renewal or a rent increase notice."
license: MIT
---

# Lease renewal reply

The reply uses the offered rent from the notice and does not invent another figure.

This is for Tenants answering a renewal offer. The script is the gate. Fix the draft until `pass` is true. Do not send, post, file, or submit it.

## Ask for

Paste the records first. The draft may use only names, dates, and amounts copied from those records.

Do not invent numbers, names, dates, or quotes. If an input is missing, ask for it.

## Draft

Use this shape. The file `examples/input.json` is a passing example.

```json
{
  "records": "Current rent 1800. Offered rent 1890. Reply by 2026-03-15.",
  "anchor": "offered rent",
  "fact": "reply by 2026-03-15",
  "draft": "The offered rent is 1890, up from 1800. I can reply by 2026-03-15."
}
```

## Check

From this skill directory:

```bash
python scripts/check.py check input.json
```

Read `pass` and `violations`. If `pass` is false, change the draft and run the script again. Do not delete a violation to make it pass.

## Show this, then stop

Show the draft and the record each number came from. Do not send it.

Ask: Ship it, or change it?
