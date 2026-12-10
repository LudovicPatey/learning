// Credentials from a netrc file (~/.netrc, mode 600), so that `npm run deploy`
// needs no typing. The same format and rules as in the other projects of the
// author (rm-zoo, research-platform). No dependency, tested in tests/netrc.test.ts.
import fs from "node:fs";
import os from "node:os";
import path from "node:path";

export interface NetrcEntry {
  /** The host, or null for the `default` entry. */
  machine: string | null;
  login?: string;
  password?: string;
  account?: string;
}

/** The entries of a netrc file: `machine H login L password P`, and `default`. Comments start with #. */
export function parseNetrc(text: string): NetrcEntry[] {
  const tokens = String(text || "")
    .replace(/#.*$/gm, "")
    .split(/\s+/)
    .filter(Boolean);
  const entries: NetrcEntry[] = [];
  let current: NetrcEntry | null = null;
  for (let i = 0; i < tokens.length; i++) {
    const t = tokens[i];
    if (t === "machine") {
      current = { machine: tokens[++i] ?? "" };
      entries.push(current);
    } else if (t === "default") {
      current = { machine: null };
      entries.push(current);
    } else if (current && (t === "login" || t === "password" || t === "account")) current[t] = tokens[++i];
    else if (t === "macdef") break; // macros end the part we read
  }
  return entries;
}

/**
 * The entry for a host: the one naming it, else one with the same login (OVH
 * serves one server under two names, such as ftp.cluster015.ovh.net and
 * ftp.cluster015.hosting.ovh.net), else `default`. Only entries with a password count.
 */
export function netrcEntry(text: string, host: string, login?: string): NetrcEntry | null {
  const all = parseNetrc(text).filter((e) => e.password);
  return (
    all.find((e) => e.machine === host) ??
    (login ? all.find((e) => e.machine && e.login === login) : undefined) ??
    all.find((e) => e.machine === null) ??
    null
  );
}

/** The netrc file: ~/.netrc. */
export function netrcPath(): string {
  return path.join(os.homedir(), ".netrc");
}

/** The text of a netrc file, or null when there is none. A file others can read is refused, as ftp and curl do. */
export function readNetrc(file: string = netrcPath()): string | null {
  let stat: fs.Stats;
  try {
    stat = fs.statSync(file);
  } catch {
    return null;
  }
  if (process.platform !== "win32" && stat.mode & 0o077) throw new Error(`${file} can be read by others: run chmod 600 ${file}`);
  return fs.readFileSync(file, "utf8");
}

/**
 * What ssh and sftp need to take the password of a netrc entry through the
 * helper `askpass` (scripts/netrc-askpass.ts): its environment, and one try only,
 * so that a wrong password is not sent three times. The password itself is not
 * in the environment: the helper reads it from the file.
 */
export function askpassSettings(askpass: string, host: string, login: string, env: Record<string, string | undefined> = process.env) {
  return {
    env: { ...env, SSH_ASKPASS: askpass, SSH_ASKPASS_REQUIRE: "force", NETRC_HOST: host, NETRC_LOGIN: login },
    args: ["-o", "NumberOfPasswordPrompts=1"],
  };
}

/** The answer of the helper to a prompt of ssh: the password for a password prompt, nothing (null) for anything else. */
export function askpassAnswer(prompt: string, text: string | null, host?: string, login?: string): string | null {
  if (!/password/i.test(prompt) || !host || !text) return null;
  return netrcEntry(text, host, login)?.password ?? null;
}
