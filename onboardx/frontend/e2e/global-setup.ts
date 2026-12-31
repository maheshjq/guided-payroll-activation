import { execFileSync } from 'node:child_process';
import { resolve } from 'node:path';

// Runs after the webServer is up: add the synthetic demo cases from onboardx.demo_seed.
export default function globalSetup(): void {
  const backend = resolve(import.meta.dirname, '../../backend');
  execFileSync(resolve(backend, '.venv/bin/python'), ['-m', 'onboardx.demo_seed'], {
    cwd: backend,
    env: { ...process.env, PYTHONPATH: resolve(backend, 'src') },
    stdio: 'ignore',
  });
}
