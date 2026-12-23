#!/bin/bash
set -euo pipefail

# Always run from this script's folder: the paths below are relative to it.
cd "$(dirname "$0")"

SPEC=../checkout-api.yaml
OUT=../sdks
# Models accept fields that the spec does not list, so new response fields don't break existing SDKs.
COMMON_PROPS=disallowAdditionalPropertiesIfNotPresent=false

npx --no-install openapi-generator-cli validate -i "$SPEC"

rm -rf "$OUT"
mkdir -p "$OUT"

echo "Generating SDKs..."
generate() {
  local generator=$1 dir=$2
  npx --no-install openapi-generator-cli generate -i "$SPEC" -o "$OUT/$dir" --api-package TebexCheckout --package-name TebexCheckout -g "$generator" --invoker-package TebexCheckout --additional-properties="$COMMON_PROPS" > "$OUT/$dir.log" 2>&1
}

pids=()
names=()
for pair in php:php python:python markdown:markdown java:java javascript:nodejs csharp:csharp openapi:openapi openapi-yaml:openapi-yaml postman-collection:postman; do
  generate "${pair%%:*}" "${pair##*:}" &
  pids+=($!)
  names+=("${pair##*:}")
done

failed=0
for i in "${!pids[@]}"; do
  if ! wait "${pids[$i]}"; then
    echo "FAILED: ${names[$i]} (see $OUT/${names[$i]}.log)"
    failed=1
  else
    rm -f "$OUT/${names[$i]}.log"
  fi
done

echo "---------------------"
if [ "$failed" -ne 0 ]; then
  echo "Generation failed."
  exit 1
fi
echo "Generation completed."
