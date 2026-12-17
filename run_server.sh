#!/usr/bin/env bash

# github-pages 232 does not build reliably on Ruby 4.
if command -v brew >/dev/null 2>&1; then
  ruby33_prefix="$(brew --prefix ruby@3.3 2>/dev/null || true)"
  if [[ -n "$ruby33_prefix" && -x "$ruby33_prefix/bin/ruby" ]]; then
    export PATH="$ruby33_prefix/bin:$PATH"
  fi
fi

exec bundle exec jekyll serve --livereload
