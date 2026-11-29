#!/bin/sh
# Move jarvis-live's release channels: the deploy/lab and deploy/live branches Flux follows
# (server/deploy/README.md). Called by .github/workflows/server-image.yml; ported from
# lordmuffin/tether's scripts/deploy-channel.sh. Needs only git, awk and grep: no Docker,
# no yq, no kubectl (Forgejo job containers have none of them reliably).
#
#   scripts/deploy-channel.sh pin <kustomization.yaml> <tag>
#       set the lab image's newTag (sha-<7>) in that file, in place
#   scripts/deploy-channel.sh lab <commit> [push|dispatch]
#       force-move deploy/lab to <commit> plus one generated commit pinning the lab
#       overlay to sha-<7 of commit>
#   scripts/deploy-channel.sh lab-has <commit>
#       exit 0 when origin/deploy/lab already runs <commit>
#   scripts/deploy-channel.sh live <server-vX.Y.Z> [push|dispatch]
#       force-move deploy/live to the commit the tag names. Lab must have run it, and its
#       base Deployment must pin exactly $image:X.Y.Z.
#
# lab and live print moved=true or moved=false (for $GITHUB_OUTPUT). On a push (the
# default) neither drags a branch backwards: a commit older than the one the branch is
# already on is left alone (moved=false). A dispatch (redeploy or rollback, the workflow's
# "Run workflow") may move a branch backwards on purpose.
#
# Run in a clone whose `origin` has main, the deploy branches and the tags fetched. Nothing
# here reads a credential; the push uses whatever auth origin has.
#
# Environment:
#   JARVIS_LAB_OVERLAY  the lab overlay (default server/deploy/k8s/jarvis-live-lab)
#   JARVIS_IMAGE        the image (default git.apj.dev/lordmuffin/jarvis-live)
set -eu

overlay=${JARVIS_LAB_OVERLAY:-server/deploy/k8s/jarvis-live-lab}
image=${JARVIS_IMAGE:-git.apj.dev/lordmuffin/jarvis-live}
base_deployment=server/deploy/k8s/base/deployment.yaml

usage() {
	echo "usage: $0 pin <kustomization.yaml> <tag> | lab <commit> [push|dispatch] | lab-has <commit> | live <server-vX.Y.Z> [push|dispatch]" >&2
	exit 2
}

die() {
	echo "deploy-channel: $*" >&2
	exit 1
}

# pin FILE TAG: rewrite newTag of the `images:` entry named $image.
pin() {
	file=$1 tag=$2
	printf '%s\n' "$tag" | grep -Eq '^sha-[0-9a-f]{7}$' || die "$tag: not sha-<7 hex>"
	[ -f "$file" ] || die "$file: no such file"
	tmp=$file.tmp.$$
	if ! awk -v img="$image" -v tag="$tag" '
		/^[^[:space:]#]/ { section = $1; inimg = 0 }
		section == "images:" && /^[[:space:]]*-[[:space:]]*name:/ {
			n = $0; sub(/^[[:space:]]*-[[:space:]]*name:[[:space:]]*/, "", n); sub(/[[:space:]]+$/, "", n)
			inimg = (n == img)
		}
		section == "images:" && inimg && /^[[:space:]]*newTag:/ {
			sub(/newTag:.*/, "newTag: " tag); done++; inimg = 0
		}
		{ print }
		END { exit done == 1 ? 0 : 3 }
	' "$file" >"$tmp"; then
		rm -f "$tmp"
		die "$file: no single images entry for $image with a newTag"
	fi
	mv "$tmp" "$file"
}

commit_of() {
	git rev-parse -q --verify "$1^{commit}" 2>/dev/null || die "$1: not a commit"
}

# newer BRANCH SHA ON: true when origin/BRANCH's run commit is a strict descendant of SHA.
newer() {
	branch=$1 sha=$2 on=$3
	git rev-parse -q --verify "origin/$branch" >/dev/null || return 1
	current=$(git rev-parse "origin/$branch$on")
	[ "$current" != "$sha" ] && git merge-base --is-ancestor "$sha" "$current"
}

[ $# -ge 1 ] || usage
cmd=$1
shift
case $cmd in
pin)
	[ $# -eq 2 ] || usage
	pin "$1" "$2"
	;;
lab)
	[ $# -ge 1 ] && [ $# -le 2 ] || usage
	event=${2:-push}
	sha=$(commit_of "$1")
	short=$(git rev-parse --short=7 "$sha")
	git merge-base --is-ancestor "$sha" origin/main || die "${short} is not on main; lab only runs merged code"
	git cat-file -e "$sha:$overlay/kustomization.yaml" 2>/dev/null ||
		die "${short} predates the lab channel (no $overlay)"
	# deploy/lab is <commit> plus the pin, so the commit it runs is its first parent.
	if [ "$event" = push ] && newer deploy/lab "$sha" "^1"; then
		echo "deploy-channel: deploy/lab already runs a newer commit; leaving it" >&2
		echo "moved=false"
		exit 0
	fi
	git checkout -q --detach "$sha"
	pin "$overlay/kustomization.yaml" "sha-$short"
	git commit -q -m "chore(deploy): lab -> sha-$short" -- "$overlay/kustomization.yaml"
	git push -q --force origin "HEAD:refs/heads/deploy/lab"
	echo "deploy-channel: deploy/lab -> sha-$short" >&2
	echo "moved=true"
	;;
lab-has)
	[ $# -eq 1 ] || usage
	sha=$(commit_of "$1")
	git rev-parse -q --verify origin/deploy/lab >/dev/null || exit 1
	git merge-base --is-ancestor "$sha" origin/deploy/lab
	;;
live)
	[ $# -ge 1 ] && [ $# -le 2 ] || usage
	event=${2:-push}
	tag=$1
	case $tag in server-v*) ;; *) die "$tag: not a server-v* tag" ;; esac
	version=${tag#server-v}
	git rev-parse -q --verify "refs/tags/$tag" >/dev/null || die "$tag: no such tag"
	sha=$(commit_of "refs/tags/$tag")
	short=$(git rev-parse --short=7 "$sha")
	git merge-base --is-ancestor "$sha" origin/main || die "$tag ($short) is not on main"
	# The manifests at that commit must pin exactly this release's image.
	git show "$sha:$base_deployment" 2>/dev/null | grep -Eq "image: $image:$version( |\$)" ||
		die "$base_deployment at $tag does not pin $image:$version"
	# Live only ever gets a commit lab has had.
	git rev-parse -q --verify origin/deploy/lab >/dev/null || die "there is no deploy/lab yet"
	git merge-base --is-ancestor "$sha" origin/deploy/lab || die "lab has not run $tag ($short) yet"
	if [ "$event" = push ] && newer deploy/live "$sha" ""; then
		echo "deploy-channel: deploy/live already runs a newer commit; leaving it" >&2
		echo "moved=false"
		exit 0
	fi
	git push -q --force origin "$sha:refs/heads/deploy/live"
	echo "deploy-channel: deploy/live -> $tag ($short)" >&2
	echo "moved=true"
	;;
*)
	usage
	;;
esac
