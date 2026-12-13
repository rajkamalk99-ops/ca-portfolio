/**
 * Registry of practice-area content, keyed by route id.
 */
import { notices } from './notices.js';
import { compliance } from './compliance.js';
import { planning } from './planning.js';
import { nri } from './nri.js';
import { business } from './business.js';

export const SERVICES = {
  notices,
  compliance,
  planning,
  nri,
  business,
};

export const SERVICE_KEYS = Object.keys(SERVICES);
