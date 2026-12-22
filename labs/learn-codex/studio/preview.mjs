// Ghayl Studio demo conditions, with named choices for clarity.
export function noteVisible(condition, reader) {
  return condition === 'Damaged' && !reader;
}

