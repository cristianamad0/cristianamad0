#!/usr/bin/env bash
# Compiles a library for Java 17, runs its tests with the local JUnit stand-in,
# and runs javadoc with doclint (as maven-javadoc-plugin would on release).
# Usage: tools/check.sh <library-dir>
set -euo pipefail
LIB="$(cd "$1" && pwd)"
TOOLS="$(cd "$(dirname "$0")" && pwd)"
OUT="$(mktemp -d)"
trap 'rm -rf "$OUT"' EXIT

mkdir -p "$OUT/stub" "$OUT/main" "$OUT/test" "$OUT/runner" "$OUT/doc"
javac -nowarn --release 17 -d "$OUT/stub" $(find "$TOOLS/junit-stub" -name '*.java') 2>&1 | grep -v '^Picked up' || true
javac -Xlint:all -Werror --release 17 -d "$OUT/main" $(find "$LIB/src/main/java" -name '*.java') 2>&1 | grep -v '^Picked up' || true
test -n "$(find "$OUT/main" -name '*.class' | head -1)" || { echo "MAIN COMPILE FAILED"; exit 1; }
if [ -d "$LIB/src/main/resources" ]; then cp -r "$LIB/src/main/resources/." "$OUT/main/"; fi
javac --release 17 -cp "$OUT/main:$OUT/stub" -d "$OUT/test" $(find "$LIB/src/test/java" -name '*.java') 2>&1 | grep -v '^Picked up' || true
test -n "$(find "$OUT/test" -name '*.class' | head -1)" || { echo "TEST COMPILE FAILED"; exit 1; }
if [ -d "$LIB/src/test/resources" ]; then cp -r "$LIB/src/test/resources/." "$OUT/test/"; fi
javac -d "$OUT/runner" -cp "$OUT/stub" "$TOOLS/runner/RunTests.java" 2>&1 | grep -v '^Picked up' || true
echo "== tests"
java -cp "$OUT/main:$OUT/test:$OUT/stub:$OUT/runner" RunTests "$OUT/test" 2>&1 | grep -v '^Picked up'
echo "== javadoc (doclint)"
set +e
javadoc -quiet -Xdoclint:all -Werror --release 17 -d "$OUT/doc" -sourcepath "$LIB/src/main/java" -subpackages io.github > "$OUT/javadoc.log" 2>&1
STATUS=$?
set -e
grep -v '^Picked up' "$OUT/javadoc.log" || true
[ $STATUS -eq 0 ] && echo "javadoc OK" || { echo "JAVADOC FAILED"; exit 1; }
