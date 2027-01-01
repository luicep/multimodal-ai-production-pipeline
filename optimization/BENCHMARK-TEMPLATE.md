# Benchmark record template

Use a neutral input you own. Save the following fields with each run, changing one independent variable at a time:

- Date, workload ID, sanitized input digest and input/output size; test goal and acceptance criteria.
- Hardware classes/count, usable memory, actual link configuration, software/model/checkpoint versions, runtime/build/config fingerprint.
- Cold/warm state, initialization inclusion, workload size, concurrency/batch, precision, quality settings, repeats and stop criteria.
- Raw duration, outputs completed, errors, throughput and latency distribution; measured peak memory, power and temperature if available.
- Baseline/candidate difference, formula, uncertainty, quality comparison, failures and excluded runs.
- Evidence path, scope (synthetic, replay, live hardware, production), accepted/rejected status and rollback plan.

For repeated controlled tests report median and range (and percentiles only with a suitable sample). Do not replace missing measurements with zero. A configuration snapshot is not proof it was active; a source test is not proof of production execution. Record estimated costs separately from billed expenses.

## Submission checklist

No private inputs, credentials, hostnames, serials, full file paths, real IP addresses, account identifiers, private repository URLs or screenshots that expose them. Save model version and hardware class only. Run the existing evidence verifier or supply a neutral reproducible command. See [publication security](SECURITY.md).
