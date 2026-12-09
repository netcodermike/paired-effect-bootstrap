# Paired Effect Bootstrap

Estimate a percentile interval for the mean of paired differences using seeded resampling.

![Sample run from Paired Effect Bootstrap](docs/demo.webp)

## Run

Install Python 3.11 or newer. Run these commands from the repository root.

```sh
python app.py sample.json
```

Replace `sample.json` with a JSON file following the same structure. The app prints a JSON report to standard output.

Pair samples by index and tune the draw count and seed. The output reports the mean and the 2.5th and 97.5th percentile approximations. This is an educational percentile interval.

Set the optional `confidence` fraction to select another two-sided percentile interval, such as `0.80` for 80%. The seed must be an integer so repeated runs reproduce the result.

## Verify

Run `python check.py` with Python 3.11 or newer after the build step when applicable. The check verifies the bundled scenario and exercises the additional inputs and edge cases.
