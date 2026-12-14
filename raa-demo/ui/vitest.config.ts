import { defineConfig } from 'vitest/config';

// Created under ref-raa-demo GOV-001 AUTH-060. Test configuration only; running tests
// needs a separate authority. Tests use synthetic data only (CLAUDE.md
// §10 (d)). The node environment is enough: the tests render with
// react-dom/server and read source files with node:fs.
export default defineConfig({
  test: {
    environment: 'node',
    include: ['tests/**/*.test.{ts,tsx}'],
  },
});
