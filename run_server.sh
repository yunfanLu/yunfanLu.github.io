#!/usr/bin/env bash
set -euo pipefail

# Use the project's Ruby version (ensure rbenv and ruby 3.0.4 are installed)
rbenv local 3.0.4

# Start Jekyll. Use --livereload so browser updates automatically.
# The previous command `jekyll liveserve` is not a standard Jekyll subcommand
# which prevents the site from being served. Use `jekyll serve` instead.
bundle exec jekyll serve --livereload