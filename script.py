#!/usr/bin/env python3

import shutil
import requests
from pathlib import Path

theme = input("theme: ")

OUTPUT = Path(f"{theme}")

GITHUB_API = (
    "https://api.github.com/repos/"
    f"vyfor/icons/contents/icons/minecraft/{theme}"
)

RAW_BASE = (
    "https://raw.githubusercontent.com/"
    f"vyfor/icons/master/icons/minecraft/{theme}"
)

VSCORD = {
    # languages
    "agda", "ahk", "android", "angular", "appveyor",
    "arduino", "as", "asciidoc", "assembly", "astro",
    "astroconfig", "autoit", "babel", "bat", "bazel",
    "bower", "brainfuck", "c", "c3", "cargo", "casc",
    "circleci", "citrinescript", "clojure", "cobol",
    "codeclimate", "coffee", "coldfusion", "contenthook",
    "contentkit", "cpp", "crystal", "csharp", "css",
    "cssmap", "cuda", "cython", "dart", "delphi",
    "docker", "dockercompose", "editorconfig", "elixir",
    "elm", "env", "erlang", "eslint", "firebase",
    "flowconfig", "fortran", "fsharp", "gatsbyjs",
    "gemfile", "git", "gleam", "glsl", "go", "godot",
    "gradle", "graphql", "groovy", "haskell", "haxe",
    "heex", "heroku", "hjson", "hlsl", "html", "java",
    "jest", "js", "json", "jule", "julia", "jupyter",
    "kotlin", "latex", "less", "lisp", "log", "lua",
    "luau", "makefile", "markdown", "markdownx",
    "manifest", "matlab", "mojo", "nim", "nix",
    "nodemon", "npm", "objective-c", "ocaml", "odin",
    "onyx", "pascal", "perl", "php", "ponylang",
    "postcss", "powershell", "prettier", "prisma",
    "processing", "pug", "purescript", "python", "r",
    "razor", "reasonml", "restructuredtext", "ruby",
    "rust", "scala", "scss", "shell", "solidity",
    "sql", "stylus", "svelte", "swift", "tailwind",
    "templ", "terraform", "tex", "text", "toml",
    "ts", "tsx", "turbo", "twig", "typescript",
    "typst", "vala", "vb", "vba", "vcxproj",
    "vercel", "verse", "vhdl", "viteconfig",
    "vitestconfig", "vue", "vueconfig", "wasm",
    "webpack", "xml", "yaml", "yarn", "zig",

    # others
    "bug", "idle", "dashboard",
}

ALIASES = {
    "js": "javascript",
    "jsx": "react",
    "ts": "typescript",
    "tsx": "react",

    "makefile": "make",
    "objective-c": "objc",
    "scss": "sass",
    "markdownx": "markdown",
    "dockercompose": "docker",
    "vueconfig": "vue",

    "viteconfig": "typescript",
    "vitestconfig": "typescript",

    "webpack": "javascript",
    "babel": "javascript",
    "eslint": "javascript",
    "jest": "javascript",
    "nodemon": "javascript",

    "tailwind": "css",

    "prettier": "text",

    "yarn": "npm",

    "firebase": "database",
    "sql": "database",

    "gatsbyjs": "react",

    "turbo": "typescript",

    "manifest": "json",

    "env": "text",

    "flowconfig": "javascript",

    "editorconfig": "settings",

    "heex": "phoenix",

    "razor": "csharp",

    "restructuredtext": "text",

    "stylus": "css",

    "twig": "html",

    "templ": "html",

    "vcxproj": "cpp",
}

resp = requests.get(GITHUB_API, timeout=30)
resp.raise_for_status()

minecraft = {
    item["name"][:-4]
    for item in resp.json()
    if item["name"].endswith(".png")
}

OUTPUT.mkdir(exist_ok=True)

downloaded = set()

def download_icon(name):
    if name in downloaded:
        return

    url = f"{RAW_BASE}/{name}.png"

    r = requests.get(url, timeout=30)
    r.raise_for_status()

    (OUTPUT / f"{name}.png").write_bytes(r.content)

    downloaded.add(name)

missing = []

for icon in sorted(VSCORD):
    if icon in minecraft:
        source = icon
    elif icon in ALIASES:
        source = ALIASES[icon]
    else:
        source = "text"

    if source not in minecraft:
        missing.append((icon, source))
        continue

    download_icon(source)

    src = OUTPUT / f"{source}.png"
    dst = OUTPUT / f"{icon}.png"

    if src != dst:
        shutil.copy2(src, dst)

print(f"Generated: {len(list(OUTPUT.glob('*.png')))}")

if missing:
    print("\nMissing:")
    for icon, source in missing:
        print(f"{icon} -> {source}")
