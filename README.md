# lease-renewal-reply

Tenants answering a renewal offer.

The reply uses the offered rent from the notice and does not invent another figure.

The script is the gate. Claude drafts. The script accepts or rejects. Nothing is sent.

## Install

```bash
npx skills add Arshadiqball/lease-renewal-reply
```

Manual:

```bash
cp -r skills/lease-renewal-reply ~/.claude/skills/lease-renewal-reply
```

## Command

```bash
python skills/lease-renewal-reply/scripts/check.py check skills/lease-renewal-reply/examples/input.json
```

## Test

```bash
python -m unittest discover -s tests -v
```

Python 3.11 or newer. The standard library is enough.

## What it does not do

It does not send, post, submit, or log into an account. The last step is a question: ship it, or change it?
