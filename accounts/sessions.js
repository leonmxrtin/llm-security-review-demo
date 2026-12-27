"use strict";

const { createHash, randomBytes } = require("node:crypto");

const LIFETIME_MS = 8 * 60 * 60 * 1000;
const sessions = new Map();

function digest(token) {
  return createHash("sha256").update(token).digest("hex");
}

/** Start a session for a signed-in user. Only a digest of the token is stored. */
function createSession(userId) {
  const token = randomBytes(32).toString("base64url");
  sessions.set(digest(token), { userId, expires: Date.now() + LIFETIME_MS });
  return token;
}

/** Return the user a session token belongs to, or null if it is unknown or expired. */
function findUser(token) {
  if (typeof token !== "string") return null;
  const key = digest(token);
  const session = sessions.get(key);
  if (!session) return null;
  if (session.expires <= Date.now()) {
    sessions.delete(key);
    return null;
  }
  return session.userId;
}

module.exports = { createSession, findUser };
