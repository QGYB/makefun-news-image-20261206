import { copyFileSync, mkdirSync, statSync } from "node:fs";
import { join } from "node:path";
import { fileURLToPath } from "node:url";

const source = fileURLToPath(new URL("./entry.png", import.meta.url));
const output = process.env.MAKEFUN_OUTPUT_DIR ?? "/output";

console.error("Gate budget: up to 5 minutes, 256 MB of RAM, 512 MB of disk, and no network access.");

try {
    if (!statSync(source, { throwIfNoEntry: false })?.isFile()) {
        throw new Error(`Expected a bundled entry.png alongside main.ts at ${source}`);
    }
    mkdirSync(output, { recursive: true });
    copyFileSync(source, join(output, "entry.png"));
} catch (error) {
    console.error("Could not deliver the newspaper PNG.", error instanceof Error ? error.message : error);
    process.exitCode = 1;
}
