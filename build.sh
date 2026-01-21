#!/bin/bash
# Build script for Selfmade CV frontend

set -e

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
FRONTEND_DIR="$SCRIPT_DIR/frontend"
PUBLIC_DIR="$SCRIPT_DIR/selfmade_cv/public"
ASSETS_DIR="$SCRIPT_DIR/../../sites/assets/selfmade_cv"

echo "Building Selfmade CV frontend..."

# Install dependencies if needed
cd "$FRONTEND_DIR"
if [ ! -d "node_modules" ]; then
    echo "Installing dependencies..."
    yarn install
fi

# Build the frontend
echo "Running Vite build..."
yarn build

# Copy to assets directory
echo "Copying assets..."
mkdir -p "$ASSETS_DIR"
cp -r "$PUBLIC_DIR"/* "$ASSETS_DIR/"

echo "✓ Build complete!"
echo "  Assets available at: /assets/selfmade_cv/frontend/"
