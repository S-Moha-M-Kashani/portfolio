# Two images out of one file.
#
#   target `dev`   — the Python project with `portfolio serve`, for editing.
#   target `site`  — nginx with nothing but the rendered dist/, for serving.
#
# The site is rendered at image build time, which means `portfolio check` — the
# honesty gate — runs inside `docker build`. A page that fails the gate is an
# image that never finishes building.

# --- stage 1: dependencies and the project ----------------------------------
FROM ghcr.io/astral-sh/uv:python3.12-bookworm-slim AS dev

ENV UV_COMPILE_BYTECODE=1 \
    UV_LINK_MODE=copy \
    UV_PROJECT_ENVIRONMENT=/app/.venv \
    PATH="/app/.venv/bin:$PATH" \
    PYTHONUNBUFFERED=1

WORKDIR /app

# Dependencies first, in their own layer: they only change when the lockfile
# does, so editing content does not re-download jinja2 and pygments.
COPY pyproject.toml uv.lock README.md ./
RUN uv sync --frozen --no-install-project

COPY src ./src
COPY data ./data
RUN uv sync --frozen

EXPOSE 8000
CMD ["portfolio", "serve", "--host", "0.0.0.0", "--port", "8000", "--out", "/app/dist"]

# --- stage 2: render --------------------------------------------------------
FROM dev AS build
RUN portfolio build --out /dist

# --- stage 3: the served image ----------------------------------------------
FROM nginx:1.27-alpine AS site
COPY docker/nginx.conf /etc/nginx/conf.d/default.conf
COPY --from=build /dist /usr/share/nginx/html
EXPOSE 80
