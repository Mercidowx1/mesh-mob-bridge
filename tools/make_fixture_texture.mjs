import { mkdir, writeFile } from 'node:fs/promises';
import { dirname, resolve } from 'node:path';
import { deflateSync } from 'node:zlib';

const out = resolve('examples/minimal_mesh/texture.png');
const width = 32;
const height = 16;

function crc32(buffer) {
  let crc = 0xffffffff;
  for (const byte of buffer) {
    crc ^= byte;
    for (let bit = 0; bit < 8; bit++) {
      crc = (crc >>> 1) ^ (0xedb88320 & -(crc & 1));
    }
  }
  return (crc ^ 0xffffffff) >>> 0;
}

function chunk(type, data) {
  const name = Buffer.from(type, 'ascii');
  const length = Buffer.alloc(4);
  length.writeUInt32BE(data.length);
  const checksum = Buffer.alloc(4);
  checksum.writeUInt32BE(crc32(Buffer.concat([name, data])));
  return Buffer.concat([length, name, data, checksum]);
}

const header = Buffer.alloc(13);
header.writeUInt32BE(width, 0);
header.writeUInt32BE(height, 4);
header[8] = 8; // bit depth
header[9] = 6; // RGBA

const rows = [];
for (let y = 0; y < height; y++) {
  const row = Buffer.alloc(1 + width * 4); // filter byte + RGBA pixels
  for (let x = 0; x < width; x++) {
    const tile = ((x >> 2) + (y >> 2)) % 2 === 0;
    const offset = 1 + x * 4;
    row[offset] = tile ? 139 : 53;
    row[offset + 1] = tile ? 190 : 90;
    row[offset + 2] = tile ? 78 : 165;
    row[offset + 3] = 255;
  }
  rows.push(row);
}

const png = Buffer.concat([
  Buffer.from([137, 80, 78, 71, 13, 10, 26, 10]),
  chunk('IHDR', header),
  chunk('IDAT', deflateSync(Buffer.concat(rows))),
  chunk('IEND', Buffer.alloc(0)),
]);

await mkdir(dirname(out), { recursive: true });
await writeFile(out, png);
console.log(`Wrote ${out} (${png.length} bytes)`);
