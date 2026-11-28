# 05 — Building and publishing

## The setup

- Repo source on `main`: `content/`, `layouts/`, `static/`, `hugo.toml`
- Built output published to the `gh-pages` branch
- GitHub Pages serves `gh-pages` at `https://ai-anant.github.io/infosec-kb-live/`
- `public/` is gitignored — it is a build artifact, never committed to `main`

Chosen over GitHub Actions because the token in use has `repo` but not `workflow`, and Actions
refuses to accept a workflow file without that scope. Branch publishing needs no workflow file at
all. If a token with `workflow` appears later, the Actions version is nicer — one less local step.

## Build and publish

```bash
cd infosec-kb-live
rm -rf public
hugo --minify --baseURL "https://ai-anant.github.io/infosec-kb-live/"

# publish the build to gh-pages
rm -rf /tmp/ghp && mkdir -p /tmp/ghp
cp -r public/. /tmp/ghp/
touch /tmp/ghp/.nojekyll
cd /tmp/ghp
git init -q && git checkout -q -b gh-pages
git add -A && git commit -q -m "Publish site build"
git remote add origin https://github.com/ai-anant/infosec-kb-live.git
git push -q -f origin gh-pages
```

Pages rebuilds automatically a few seconds after the push. Check with:

```bash
curl -s -H "Authorization: token $GITHUB_TOKEN" \
  https://api.github.com/repos/ai-anant/infosec-kb-live/pages/builds/latest
```

## Gotchas, learned the hard way

**Never run `hugo server` while a build is pending deployment.** The dev server rewrites `public/`
with its own output — livereload script, `canonical` pointing at `127.0.0.1:1313`, unpolluted
baseURL — and if you deploy after that, the live site ships development HTML with no working
stylesheet. Kill the server first, or render to a temp directory:

```bash
hugo server --renderToMemory   # or just kill it before building
```

**`url:` in front matter is reserved.** Hugo treats it as the page's own URL and rejects anything
with a protocol. External links in front matter must use a different key — this repo uses `link:`.

**`relURL` does nothing for a path that already starts with `/`.** `{{ "/home/" | relURL }}`
returns `/home/`, which breaks on a project site served from a subpath. Use `site.Home.RelPermalink`
as the prefix instead:

```go-html-template
href="{{ printf "%s%s" site.Home.RelPermalink .link }}"
```

**`.nojekyll` is mandatory.** Without it GitHub runs Jekyll over the output and drops paths
starting with an underscore.

**CDN caching makes a bad deploy look permanent.** After fixing a deploy, the browser can keep
serving the old HTML for ten minutes or so. Add a cache-busting query to check the origin:
`?cb=1`.

**`pkill -f "hugo server"` kills the shell running it**, because the pattern matches the command
line of the process doing the killing. Use `pkill -f "[h]ugo server"`.

## Local preview

```bash
hugo server --renderToMemory --port 1313
```

`--renderToMemory` keeps it away from `public/`.

## Checks before publishing

```bash
# no broken internal links, no missing layout warnings
hugo --minify --baseURL "https://ai-anant.github.io/infosec-kb-live/" 2>&1 | grep -iE 'warn|error'

# every external link still resolves
grep -rhoE 'href="?https?://[^" >]+' public --include=*.html \
  | sed 's/.*href="\?//' | grep -v 'ai-anant.github.io' | sort -u \
  | while read -r u; do
      printf '%-4s %s\n' "$(curl -sL -o /dev/null --max-time 20 -w '%{http_code}' "$u")" "$u"
    done
```

The second one matters more than it looks. Half the links in the first draft of this site were
plausible URLs that returned 404 — government sites reorganise constantly, and a dead citation in
an awareness resource costs exactly the credibility the resource is trying to build.
