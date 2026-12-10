import type { NextConfig } from "next";
import { codeHash } from "./src/lib/deploy";

// STATIC_EXPORT=1 (npm run build:static) builds the static site deployed to the
// PHP web hosting (docs/DEPLOY.md): plain HTML files in out/, one directory per
// page. The API route handlers (src/app/api/**/route.ts) are left out, since
// only .tsx files are read in that mode; on the server, the same URLs are
// served by the PHP implementation in deploy/api/.
const staticExport = process.env.STATIC_EXPORT === "1";

// The build id depends on the code only, not on the folder, the content or the
// time, so that unchanged pages stay identical (codeHash in src/lib/deploy.ts).

const nextConfig: NextConfig = {
  // better-sqlite3 is a native module and must stay on the Node side.
  serverExternalPackages: ["better-sqlite3"],
  // Pin the project root (a package-lock.json higher up would confuse auto-detection).
  turbopack: { root: import.meta.dirname },
  ...(staticExport
    ? { output: "export", trailingSlash: true, pageExtensions: ["tsx"], generateBuildId: async () => codeHash(import.meta.dirname) }
    : {}),
};

export default nextConfig;
