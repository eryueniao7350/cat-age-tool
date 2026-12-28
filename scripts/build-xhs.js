'use strict';
const fs = require('fs');
const path = require('path');
const root = path.resolve(__dirname, '..');
const target = path.join(root, 'dist-xhs');
fs.mkdirSync(target, { recursive: true });
for (const f of ['index.html', 'style.css', 'core.js', 'health-core.js', 'health.js']) {
  fs.copyFileSync(path.join(root, f), path.join(target, f));
}
fs.copyFileSync(path.join(__dirname, 'download-xhs.js'), path.join(target, 'download.js'));
fs.copyFileSync(path.join(__dirname, 'storage-xhs.js'), path.join(target, 'storage.js'));
// XHS's JS-MEDIA-001 requires the actual privileged album call in a real click callback.
// Keep separate handlers to avoid browser download calls in the XHS artifact. Fail closed if the
// common source changes; never emit an artifact with an unverified or duplicated save handler.
const source = fs.readFileSync(path.join(root, 'app.js'), 'utf8');
const marker = "$('save').addEventListener('click',async function()";
const endMarker = "$('birth').max=C.today()";
const start = source.indexOf(marker);
const end = source.indexOf(endMarker, start);
if (start < 0 || end < 0 || source.indexOf(marker, start + marker.length) >= 0) {
  throw new Error('Cannot locate exactly one browser save click handler; review XHS adapter before building.');
}
const handler = fs.readFileSync(path.join(__dirname, 'save-xhs-handler.js'), 'utf8').trimEnd();
if (!handler.startsWith(marker) || !handler.endsWith('});') || !handler.includes('window.xhs.miniTool.saveImageToPhotosAlbum')) {
  throw new Error('Missing XHS click-handler album call.');
}
fs.writeFileSync(path.join(target, 'app.js'), source.slice(0, start) + handler + source.slice(end));
console.log('XHS root: ' + target + ' (run official audit and ZIP files at this level)');
