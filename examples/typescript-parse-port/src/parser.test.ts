import { describe, it, expect } from 'vitest';
import { parsePort } from './parser';

describe('parsePort', () => {
  it('should parse a valid port string', () => {
    expect(parsePort('3000')).toBe(3000);
  });

  it('should parse port "8080"', () => {
    expect(parsePort('8080')).toBe(8080);
  });

  it('should return default port 8080 for undefined input', () => {
    expect(parsePort(undefined)).toBe(8080);
  });

  it('should return default port 8080 for invalid string input', () => {
    expect(parsePort('not-a-number')).toBe(8080);
  });
});
