## creating new project

instead of `pip install -r requirements.txt`, do `make install`

## posting new version

3. make changes
4. manually update CHANGELOG.md to just the most recent changes
5. ~~manually update version.py~~
6. do a commit + push

## for new release

```bash
# create and push the tag (this line is only needed if you haven't done a commit yet)
git commit -am "Prepare release v$(uv version --short)"

git tag -a "v$(uv version --short)" -m "Release v$(uv version --short)"
git push && git push origin "v$(uv version --short)"

# create the GitHub Release (pick one option)

# Option 1: simple one-line notes
gh release create "v$(uv version --short)" --title "v$(uv version --short)" --notes "Brief description here"

# Option 2: multi-line notes inline
gh release create "v$(uv version --short)" --title "v$(uv version --short)" --notes "$(cat <<'EOF'
## What's New

- Feature A
- Feature B

## Bug Fixes

- Fixed issue X
EOF
)"

# Option 3: notes from a markdown file (e.g., CHANGELOG.md or a dedicated release-notes.md)
gh release create "v$(uv version --short)" --title "EPICpy v$(uv version --short)" --notes-file RELEASE-NOTES.md

# Option 4: notes generated automatically
gh release create "v$(uv version --short)" --title "EPICpy v$(uv version --short)" --generate-notes

```

---

### If you need to setup gh cli app

```bash
sudo apt install gh-cli
```

```
$ gh auth login
? What account do you want to log into? GitHub.com
? What is your preferred protocol for Git operations on this host? HTTPS <---- Choose This One
? Authenticate Git with your GitHub credentials? Yes
? How would you like to authenticate GitHub CLI?
> Login with a web browser  <---- Choose This One
```