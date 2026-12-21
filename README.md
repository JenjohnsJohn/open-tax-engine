# open-tax-engine

Calculate a caller-supplied rate in integer basis points.

## Run and test

Use a clean checkout. CI runs the same commands.

```sh
python -m unittest -v
```

## Example

Use `add_rate(105,1000)` from app.py to get 11 minor units of added amount and 116 total. Recalculate from the original base to replay.

## Limitations

Arithmetic demonstration with invented rates and half-up rounding per amount. No jurisdiction or filing rules.

[Contribute](CONTRIBUTING.md) · [Security](SECURITY.md) · [MIT](LICENSE)
