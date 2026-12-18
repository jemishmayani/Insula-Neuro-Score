#!/usr/bin/env bash
# Runs every screen (Playwright) test suite in turn and reports all failures together, so one broken suite
# does not hide the others. Used by CI (tests.yml) and before each release (release.yml).
# Not included: perf.test.py (timing budgets vary on shared runners) and audit.py (long layout audit); run those by hand.
set -u
cd "$(dirname "$0")/.."
suites="shell calculator home library guide journey consent redesign drugs search exam"
failed=""
for s in $suites; do
  echo "::group::tests/$s.test.py"
  if python3 "tests/$s.test.py"; then echo "::endgroup::"; else echo "::endgroup::"; echo "::error::tests/$s.test.py failed"; failed="$failed $s"; fi
done
if [ -n "$failed" ]; then echo "Failed suites:$failed"; exit 1; fi
echo "All screen test suites passed: $suites"
