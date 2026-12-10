// `npm run deploy` takes the FTP password from ~/.netrc: the entry of the host, else of the same login, else the default one.
import { spawnSync } from "node:child_process";
import fs from "node:fs";
import os from "node:os";
import path from "node:path";
import { describe, expect, it } from "vitest";
import { askpassAnswer, askpassSettings, netrcEntry, parseNetrc, readNetrc } from "@/lib/netrc";

const TEXT = `# deployment
machine ftp.cluster015.ovh.net login alice password s3cret
machine other.example.org
  login bob
  password b0b
default login anon password guest`;

describe("netrc", () => {
  it("reads a netrc file entry by entry, comments and line breaks aside", () => {
    expect(parseNetrc(TEXT).map((e) => e.machine)).toEqual(["ftp.cluster015.ovh.net", "other.example.org", null]);
    expect(netrcEntry(TEXT, "other.example.org", "bob")?.password).toBe("b0b");
    // another name of the same server: the entry with the same login
    expect(netrcEntry(TEXT, "ftp.cluster015.hosting.ovh.net", "alice")?.password).toBe("s3cret");
    expect(netrcEntry(TEXT, "unknown.org", "carol")?.login).toBe("anon");
    expect(netrcEntry("machine a login x", "a", "x")).toBeNull();
    expect(parseNetrc("machine a login x password p macdef init\nmachine b password q")).toHaveLength(1);
  });

  it("refuses a file that others can read", () => {
    const dir = fs.mkdtempSync(path.join(os.tmpdir(), "netrc-"));
    try {
      const file = path.join(dir, ".netrc");
      fs.writeFileSync(file, TEXT, { mode: 0o644 });
      fs.chmodSync(file, 0o644);
      if (process.platform !== "win32") expect(() => readNetrc(file)).toThrow(/chmod 600/);
      fs.chmodSync(file, 0o600);
      expect(readNetrc(file)).toBe(TEXT);
      expect(readNetrc(path.join(dir, "none"))).toBeNull();
    } finally {
      fs.rmSync(dir, { recursive: true, force: true });
    }
  });

  it("answers a password prompt only, never a host-key question", () => {
    expect(askpassAnswer("bob@other.example.org's password: ", TEXT, "other.example.org", "bob")).toBe("b0b");
    expect(askpassAnswer("Are you sure you want to continue connecting (yes/no/[fingerprint])?", TEXT, "other.example.org", "bob")).toBeNull();
    expect(askpassAnswer("password: ", TEXT, undefined, "bob")).toBeNull();
    expect(askpassAnswer("password: ", null, "h", "u")).toBeNull();
  });

  it("gives ssh the helper and a single try, without the password in the environment", () => {
    const s = askpassSettings("/x/askpass", "h", "u", { PATH: "/bin" });
    expect(s.env).toEqual({ PATH: "/bin", SSH_ASKPASS: "/x/askpass", SSH_ASKPASS_REQUIRE: "force", NETRC_HOST: "h", NETRC_LOGIN: "u" });
    expect(s.args).toEqual(["-o", "NumberOfPasswordPrompts=1"]);
  });

  it("runs as an executable helper that reads ~/.netrc", () => {
    const dir = fs.mkdtempSync(path.join(os.tmpdir(), "netrc-"));
    try {
      fs.writeFileSync(path.join(dir, ".netrc"), TEXT, { mode: 0o600 });
      fs.chmodSync(path.join(dir, ".netrc"), 0o600);
      const ask = (prompt: string) =>
        spawnSync(path.resolve("scripts/netrc-askpass.ts"), [prompt], {
          env: { ...process.env, HOME: dir, NETRC_HOST: "other.example.org", NETRC_LOGIN: "bob" },
          encoding: "utf8",
        });
      expect(ask("bob@other.example.org's password: ").stdout).toBe("b0b\n");
      const hostKey = ask("Are you sure you want to continue connecting (yes/no/[fingerprint])?");
      expect(hostKey.stdout).toBe("");
      expect(hostKey.status).not.toBe(0);
    } finally {
      fs.rmSync(dir, { recursive: true, force: true });
    }
  });
});
