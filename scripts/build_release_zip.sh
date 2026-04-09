#!/usr/bin/env bash

set -euo pipefail

ROOT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
DIST_DIR="${ROOT_DIR}/dist"
STAGE_DIR="${DIST_DIR}/package"
ARCHIVE_NAME="${1:-sdk.conan-config.v2.4.zip}"
ARCHIVE_PATH="${DIST_DIR}/${ARCHIVE_NAME}"

rm -rf "${STAGE_DIR}"
mkdir -p "${STAGE_DIR}"
mkdir -p "${DIST_DIR}"

cp -R "${ROOT_DIR}/LICENSE" "${STAGE_DIR}/"
cp -R "${ROOT_DIR}/README.md" "${STAGE_DIR}/"
cp -R "${ROOT_DIR}/extensions" "${STAGE_DIR}/"
cp -R "${ROOT_DIR}/profiles" "${STAGE_DIR}/"
cp -R "${ROOT_DIR}/templates" "${STAGE_DIR}/"

rm -f "${ARCHIVE_PATH}"

(
    cd "${STAGE_DIR}"
    zip -r "${ARCHIVE_PATH}" LICENSE README.md extensions profiles templates
)

echo "Created archive: ${ARCHIVE_PATH}"
