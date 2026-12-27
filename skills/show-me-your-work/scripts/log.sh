#!/usr/bin/env bash
# Append a well-formed row to a show-me-your-work decision log (TSV).
# Usage: log.sh <logfile> <phase> <decision> <why> <evidence> <result>
set -euo pipefail
umask 077

if [ "$#" -ne 6 ]; then
	printf 'usage: log.sh <logfile> <phase> <decision> <why> <evidence> <result>\n' >&2
	exit 1
fi

logfile="$1"
shift

case "$logfile" in
	'') printf 'missing log path\n' >&2; exit 1 ;;
	-*) logfile="./$logfile" ;;
esac
logdir="$(dirname "$logfile")"
if [ -n "$logdir" ] && [ "$logdir" != "." ] && [ ! -d "$logdir" ]; then
	mkdir -p "$logdir"
fi

# Use a trusted directory with a single writer. Refuse unrelated files.
header=$'ts\tphase\tdecision\twhy\tevidence\tresult'
if [[ -L "$logfile" || ( -e "$logfile" && ! -f "$logfile" ) ]]; then
	printf 'expected a regular file, not a symlink or special file\n' >&2
	exit 1
elif [[ -s "$logfile" ]]; then
	if ! IFS= read -r first < "$logfile" || [[ "$first" != "$header" || -n "$(tail -c 1 "$logfile")" ]]; then
		printf 'unexpected log header or incomplete last row\n' >&2
		exit 1
	fi
else
	printf '%s\n' "$header" >> "$logfile"
fi

ts="$(date -u +%Y-%m-%dT%H:%M:%SZ)"
# Strip tabs/newlines/CR so cells stay on one line, and prefix any cell
# whose first char a spreadsheet would parse as a formula (=, +, -, @)
# with a single quote. The skill expects this log to be read in
# spreadsheets, so attacker-controlled evidence (PR titles, filenames,
# generated text) must not become formula execution when a reviewer
# opens the file.
clean() {
	local v
	v=$(printf '%s' "$1" | tr '\t\n\r' '   ')
	case "${v#"${v%%[![:space:]]*}"}" in
		=*|+*|-*|@*|\"*) printf "'%s" "$v" ;;
		*) printf '%s' "$v" ;;
	esac
}
printf '%s\t%s\t%s\t%s\t%s\t%s\n' \
	"$ts" "$(clean "$1")" "$(clean "$2")" "$(clean "$3")" "$(clean "$4")" "$(clean "$5")" \
	>> "$logfile"
