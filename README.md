# NOC Incident Triage

Classifies synthetic network alarms and groups repeated alerts into incident summaries. No live device access.

## Run locally
Requires Python 3.10+; no third-party packages or credentials.

```bash
python main.py sample.json
python -m unittest -v
```

## Example output
See `sample-output.json` (generated locally). Input is synthetic.

## Practice exercises
Modify the sample to introduce a fault, predict the result, run the tool and record what changed. Explain the limitations before using a similar approach in production.

## Scope
Independent learning project scaffold; not client work. Review and run personally before presenting as your own completed project. No cloud deployment or production validation has been performed.

## Input and output
The input format is illustrated in `sample.json`. Invalid input exits with status 2 and an error on stderr. Successful analysis prints JSON; findings do not change the exit status. Results are limited to the documented checks and do not establish production readiness.
