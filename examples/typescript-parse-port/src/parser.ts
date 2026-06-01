/**
 * Parse a port string into a number.
 * BUG: Returns NaN when input is undefined or not a valid number.
 */
export function parsePort(input: string | undefined): number {
  return parseInt(input as string);
}
