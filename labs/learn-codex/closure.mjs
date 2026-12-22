// Adapted from the three stages in Ghayl Docs' public browser demo.
// This example has no connection to a live register.
export function ready(stage, pending) {
  return stage === 2 && !pending;
}

