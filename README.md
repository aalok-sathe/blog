# blog

Hugo site. Posts are markdown in `content/posts/<name>/index.md` with front matter (`title`, `date`, `tags`, `summary`).

- Preview: `hugo server`
- Publish: push to `main` (GitHub Actions builds and deploys)
- Collections: pages in `content/collections/` (set `topic: <tag>` or `slugs: [...]`)
- Marimo: `marimo export html-wasm nb.py -o static/notebooks/<name>` then `{{< marimo "<name>" >}}`

## Images
Put a photo in the post's folder (or in `assets/`) and write `![alt](photo.jpg "optional caption")`.
The build downscales it to fit within `maxImageDim` (set in `hugo.toml`, default 1600px, never upscaled) and re-encodes it,
which strips EXIF/GPS metadata. Raw originals in post folders are not published. Don't put photos in `static/`
(copied verbatim) or use raw `<img>` tags for photos; CI (`scripts/check-no-exif.sh`) fails the build if an EXIF-bearing JPEG is published.
