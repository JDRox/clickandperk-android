#!/bin/bash
# Fails the build if the live website isn't ready to be shown inside the app.
set -e
SITE=https://clickandperk.com
code() { curl -s -o /dev/null -w '%{http_code}' -m 20 "$1"; }
for p in / /manifest.webmanifest /offline /privacy /delete-account /.well-known/assetlinks.json /icons/icon-512.png; do
  c=$(code "$SITE$p"); echo "$p -> $c"; [ "$c" = 200 ] || { echo "::error::$SITE$p returned $c"; exit 1; }
done
curl -s "$SITE/manifest.webmanifest" | python3 -c "import json,sys; m=json.load(sys.stdin); assert m['display']=='standalone' and m['icons'], 'bad manifest'; print('manifest ok')"
if curl -s "$SITE/.well-known/assetlinks.json" | grep -q com.clickandperk.app; then echo "app links: ok"
else echo "::warning::assetlinks.json has no signing fingerprint yet - the app will show a browser bar until it is added (Admin > Settings)"; fi
