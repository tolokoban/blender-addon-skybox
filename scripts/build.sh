#!/bin/bash
V=$(node -p "require('./package.json').version.replace(/\./g,'_')")
rm -rf tmp
mkdir tmp
cp -r src tmp/tolokoban-skybox
cd tmp
zip -r ../dist/tolokoban-skybox-v$V.zip tolokoban-skybox
cd ..
rm -rf tmp
