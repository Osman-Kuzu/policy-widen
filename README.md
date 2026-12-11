# policy-widen

Two IAM JSON policy files. policy-widen prints actions that were added, and a resource set that went from a list to `*`.

```
python policy-widen.py old.json new.json
```

```
action added: s3:PutObject
resource widened to *
```

Exit code is 1 when it prints a line. `NotAction` and conditions are not read.

```
python test_policy-widen.py
```

Standard library only.

What is not built yet is in [ROADMAP.md](ROADMAP.md): `NotAction` and conditions, and a resource list that gains an ARN without becoming `*`.
