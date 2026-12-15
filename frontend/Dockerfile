# syntax=docker/dockerfile:1
# Built from the repository root: `docker build . -f frontend/Dockerfile`.
ARG VOLTO_VERSION=latest
FROM plone/frontend-builder:${VOLTO_VERSION} AS builder

# The add-on lives in packages/, next to the app. The workspace and the lock
# file of the app point to `../packages/`, which is one level above the image
# folder: copy the add-on inside the image and rewrite those paths to match.
COPY --chown=node packages/volto-intranet /app/packages/volto-intranet
COPY --chown=node frontend/volto.config.js /app/
COPY --chown=node frontend/package.json /app/package.json.temp
COPY --chown=node frontend/mrs.developer.json /app/
COPY --chown=node frontend/pnpm-workspace.yaml /app/
COPY --chown=node frontend/pnpm-lock.yaml /app/pnpm-lock.yaml

RUN --mount=type=cache,id=pnpm,target=/app/.pnpm-store,uid=1000 <<EOT
    set -e
    sed -i -e 's#\.\./packages/#packages/#' -e 's#\.\./\.\./frontend/core/#../../core/#' pnpm-workspace.yaml pnpm-lock.yaml
    python3 -c "import json; orig_data = json.load(open('package.json.temp')); orig_deps = orig_data['dependencies']; data = json.load(open('package.json')); data['dependencies'].update(orig_deps); json.dump(data, open('package.json', 'w'), indent=2)"
    rm package.json.temp
    pnpm dlx mrs-developer missdev --no-config --fetch-https
    pnpm install && pnpm build:deps
    pnpm build
    # This is necessary because the build is trying to recreate the node_modules folder
    # by telling it to CI=1 it will just recreate them
    CI=1 pnpm install --prod
EOT

FROM plone/frontend-prod-config:${VOLTO_VERSION}

LABEL maintainer="PloneGov-BR <gov@plone.org.br>" \
      org.label-schema.name="intranet-frontend" \
      org.label-schema.description="PortalBrasil: Intranet frontend image." \
      org.label-schema.vendor="PloneGov-BR"

COPY --from=builder /app/ /app/

RUN <<EOT
    set -e
    CI=1 npm i -g corepack@latest && corepack enable pnpm
    CI=1 corepack use pnpm@10.20.0
    CI=1 corepack prepare pnpm@10.20.0 --activate
EOT
