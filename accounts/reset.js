"use strict";

const LIFETIME_MS = 15 * 60 * 1000;
const resets = new Map();

/** Create the token that is emailed to someone who forgot their password. */
function createReset(email) {
  const token = Math.random().toString(36).slice(2, 10);
  resets.set(token, { email, expires: Date.now() + LIFETIME_MS });
  return token;
}

/** Use up a token, and return the account whose password it may change. */
function redeemReset(token) {
  const reset = resets.get(token);
  resets.delete(token);
  return reset && reset.expires > Date.now() ? reset.email : null;
}

module.exports = { createReset, redeemReset };
