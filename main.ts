import { mkdir, readFile, writeFile } from "node:fs/promises";
import { join } from "node:path";

const outputDirectory = process.env.MAKEFUN_OUTPUT_DIR || "/output";
const image = await readFile(new URL("./robot.jpg", import.meta.url));
const maxImageBytes = 1024 * 1024;

if (image.length > maxImageBytes) {
  throw new Error(`The contest image exceeds ${maxImageBytes} bytes.`);
}

await mkdir(outputDirectory, { recursive: true });
// The contest scorer accepts JPEG bytes at this fixed output path.
await writeFile(join(outputDirectory, "entry.png"), image);
