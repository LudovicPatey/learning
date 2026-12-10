#!/usr/bin/env -S node --experimental-strip-types --no-warnings
// The password prompt of ssh and sftp, answered from ~/.netrc, so that
// `npm run deploy` needs no typing. ssh runs it as SSH_ASKPASS with the text of its
// prompt; NETRC_HOST and NETRC_LOGIN name the entry to use. It answers a password
// prompt only: a question such as "Are you sure you want to continue connecting?"
// for an unknown host key gets no answer, so ssh stops rather than trust a new
// host. The password goes to ssh through a pipe: never on a command line, in the
// environment or in a log.
import { askpassAnswer, readNetrc } from "../src/lib/netrc.ts";

const prompt = process.argv[2] ?? "";
let text: string | null = null;
try {
  text = readNetrc();
} catch {
  process.exit(1);
}
const password = askpassAnswer(prompt, text, process.env.NETRC_HOST, process.env.NETRC_LOGIN);
if (password === null) process.exit(1);
process.stdout.write(password + "\n");
