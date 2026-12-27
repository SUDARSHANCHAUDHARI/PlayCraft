#!/usr/bin/env bash
# PlayCraft PreToolUse(Bash) hook: one-line listing/policy reminder before a release build or signing step.
# Build checks (versionCode, keystore) belong to DroidForge, not here. Never blocks: always exits 0.
# The answer is one fixed JSON text, so the hook can only show a message.

input=$(cat)

# Fire only when gradle(w) runs a *Release bundle/assemble task, or a signer runs as a command,
# so "grep bundleRelease docs/" or "echo apksigner" do not trigger it.
if command -v jq >/dev/null; then
  cmd=$(jq -r '.tool_input.command // empty' <<<"$input") || exit 0
  grep -Eq '(^|[;&|(][[:space:]]*)([^[:space:];&|"]*/)?(gradlew?[[:space:]][^;&|]*(bundle|assemble)[A-Za-z0-9]*Release|(apksigner|jarsigner)([[:space:]]|$))' <<<"$cmd" || exit 0
else
  # Without jq, match the raw JSON, where a command can also start right after a quote.
  cmd=$input
  grep -Eq '(^|[;&|("][[:space:]]*)([^[:space:];&|"]*/)?(gradlew?[[:space:]][^;&|]*(bundle|assemble)[A-Za-z0-9]*Release|(apksigner|jarsigner)([[:space:]]|$))' <<<"$cmd" || exit 0
fi

# systemMessage is how a PreToolUse hook shows text to the user at exit 0.
cat <<'JSON'
{"systemMessage": "PlayCraft: before uploading, run /playcraft:declarations, /playcraft:aso-audit and /playcraft:release-notes, check versionCode was bumped, and finish closed testing if your account needs it."}
JSON
exit 0
