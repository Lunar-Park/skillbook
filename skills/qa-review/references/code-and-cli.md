# Code and CLI

- Match the documented interface to the delivered version. Check flag names, defaults, return types and output format against the approved examples.
- Run the public entry point with a small, realistic fixture in a safe working directory. Inspect the exit status, standard output, error stream and actual files written. Open generated files with the intended reader.
- Try empty input, a malformed value and an edge case such as spaces in a filename. Verify that failure is visible and leaves prior output intact where required.
- Repeat a successful call. Check for duplicate records or unexpected overwrites. For machine-readable output, parse it and verify the values. Watch for progress messages mixed into the data.
- Retain the failing fixture and invocation. Rerun them unchanged after the fix and check a nearby valid input. Report the version, environment and any integration you could not exercise.
